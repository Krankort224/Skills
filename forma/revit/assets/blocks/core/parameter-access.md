# Explicit parameter access and verified writes

## Contents

- [Contract](#contract)
- [Purpose](#purpose)
- [Inputs and outputs](#inputs-and-outputs)
- [Implementation](#implementation)
- [Adaptation and limits](#adaptation-and-limits)
- [Verification](#verification)
- [Provenance](#provenance)

## Contract

| Field | Value |
|---|---|
| id | parameter-access |
| group | core |
| status | reviewed |
| runtime | Revit 2022 / Dynamo 2.12 / IronPython 2.7; Python 3 with compatible Revit host |
| verification | offline |
| dependencies | none |
| mutation | document-write |
| purpose | Resolve and convert typed values |
| result | Read, plan or checked write |
| transaction | Caller for writes |

## Purpose

Resolve exactly one parameter in an explicit instance or type scope. Read a typed value, prepare a typed write without changing the document, and apply a prepared write with verified readback.

## Inputs and outputs

- `resolve_parameter(doc, element, scope, selector, api=None)` accepts `{'kind': 'bip'|'guid'|'name', 'value': ...}`. It returns `resolved`, `missing` or `ambiguous`, with native owner and parameter handles for a resolved match.
- `read_parameter(resolved, unit=None, internal_units=False)` returns `read` with the typed value in `readback`, or the missing, ambiguous or unsupported-storage status. Double values require a compatible Forge `unit` or explicit `internal_units=True`. Integer and ElementId values are exact integers.
- `prepare_parameter_write(resolved, value, unit=None, internal_units=False, tolerance=1e-9)` returns a plan with `previous`, `requested` and `readback`, and a status of `planned`, `unchanged`, `read_only`, `missing`, `ambiguous` or `unsupported_storage`. Tolerance applies to Double comparisons in the requested read/write units. Preparation has no setter and needs no open transaction.
- `apply_parameter_write(plan)` returns non-planned results unchanged. For a planned write it requires a caller-owned open transaction, re-resolves the target, checks the expected value and writable state, writes the native typed value and reads it back. Results are `changed`, `stale_plan` or `verification_failed`. A failed setter or read may raise. Use [transaction-receipt](transaction-receipt.md) to arrange rollback after an unsuccessful application.

## Implementation

```python
# -*- coding: utf-8 -*-
import math

try:
    _parameter_text_types = (basestring,)
except NameError:
    _parameter_text_types = (str,)


def _parameter_finite(number):
    number = float(number)
    if math.isnan(number) or math.isinf(number):
        raise ValueError('Nonfinite numeric value')
    return number


def resolve_parameter(doc, element, scope, selector, api=None):
    if api is None:
        import Autodesk.Revit.DB as api
    if scope not in ('instance', 'type'):
        raise ValueError('Explicit instance or type scope required')
    if doc is None or element is None or element.Document != doc:
        raise ValueError('Element must belong to the supplied document')
    owner = element
    if scope == 'type':
        owner = (element if isinstance(element, api.ElementType) else
                 doc.GetElement(element.GetTypeId()))
    elif isinstance(element, api.ElementType):
        raise ValueError('An ElementType requires scope=type')
    result = {'scope': scope, 'status': 'missing', 'writable': False,
              'owner': owner, '_context': (doc, element, scope, dict(selector), api)}
    if owner is None:
        return result
    if owner.Document != doc:
        raise ValueError('Parameter owner must belong to supplied document')
    kind = selector.get('kind')
    key = selector.get('value')
    if kind == 'name':
        parameters = list(owner.GetParameters(key))
    elif kind == 'bip':
        if isinstance(key, _parameter_text_types):
            key = getattr(api.BuiltInParameter, key)
        parameter = owner.get_Parameter(key)
        parameters = [] if parameter is None else [parameter]
    elif kind == 'guid':
        from System import Guid
        parameter = owner.get_Parameter(Guid(str(key)))
        parameters = [] if parameter is None else [parameter]
    else:
        raise ValueError('selector kind must be bip, guid or name')
    if len(parameters) != 1:
        result['status'] = 'ambiguous' if parameters else 'missing'
        result['match_count'] = len(parameters)
        return result
    parameter = parameters[0]
    storage = str(parameter.StorageType)
    try:
        data_type = parameter.Definition.GetDataType()
    except AttributeError:
        data_type = None
    try:
        native_unit = parameter.GetUnitTypeId()
    except Exception:
        native_unit = None
    result.update({'status': 'resolved', 'storage': storage,
                   'data_type': str(data_type), '_data_type': data_type,
                   'native_unit': str(native_unit), 'parameter': parameter,
                   'writable': not parameter.IsReadOnly})
    return result


def read_parameter(resolved, unit=None, internal_units=False):
    if unit is not None and internal_units:
        raise ValueError('Choose external unit or explicit internal units')
    result = dict((key, value) for key, value in resolved.items()
                  if not key.startswith('_'))
    result.update({'previous': None, 'readback': None,
                   'requested': None, 'changed': False})
    if resolved['status'] != 'resolved':
        return result
    storage = resolved['storage']
    parameter = resolved['parameter']
    api = resolved['_context'][-1]
    result['writable'] = not parameter.IsReadOnly
    if unit is not None and storage in ('Integer', 'String', 'ElementId'):
        raise ValueError('%s does not accept a unit' % storage)
    if storage == 'Double':
        if unit is None and not internal_units:
            raise ValueError('Double requires unit or internal_units=True')
        data_type = resolved['_data_type']
        if unit is not None and (data_type is None or
                                 not api.UnitUtils.IsValidUnit(data_type, unit)):
            raise ValueError('Unit incompatible with parameter data type')
        value = _parameter_finite(parameter.AsDouble())
        if unit is not None:
            value = _parameter_finite(api.UnitUtils.ConvertFromInternalUnits(value, unit))
    elif storage == 'Integer':
        value = parameter.AsInteger()
    elif storage == 'String':
        value = parameter.AsString()
    elif storage == 'ElementId':
        value = _parameter_id_value(parameter.AsElementId())
    else:
        result['status'] = 'unsupported_storage'
        return result
    result.update({'status': 'read', 'previous': value, 'readback': value})
    return result


def _parameter_id_value(element_id):
    if hasattr(element_id, 'Value'):
        return int(element_id.Value)
    if hasattr(element_id, 'IntegerValue'):
        return int(element_id.IntegerValue)
    raise ValueError('Native ID has no Value or IntegerValue')


def _parameter_equal(storage, a, b, tolerance):
    if storage == 'Double':
        return abs(a - b) <= tolerance
    return a == b


def prepare_parameter_write(resolved, value, unit=None, internal_units=False,
                            tolerance=1e-9):
    tolerance = _parameter_finite(tolerance)
    if tolerance < 0:
        raise ValueError('Negative tolerance')
    result = read_parameter(resolved, unit, internal_units)
    result['requested'] = value
    if result['status'] != 'read':
        return result
    storage = resolved['storage']
    api = resolved['_context'][-1]
    if storage == 'Double':
        target = converted = _parameter_finite(value)
        if unit is not None:
            converted = _parameter_finite(api.UnitUtils.ConvertToInternalUnits(target, unit))
    elif storage == 'String':
        if not isinstance(value, _parameter_text_types):
            raise ValueError('String requires text, not implicit coercion')
        target = converted = value
    else:
        try:
            target = int(value)
        except (ValueError, TypeError, OverflowError):
            raise ValueError('%s requires an exact integer' % storage)
        if not isinstance(value, _parameter_text_types) and target != value:
            raise ValueError('%s requires an exact integer' % storage)
        converted = api.ElementId(target) if storage == 'ElementId' else target
    previous = result['previous']
    if _parameter_equal(storage, previous, target, tolerance):
        result['status'] = 'unchanged'
    elif not result['writable']:
        result['status'] = 'read_only'
    else:
        result['status'] = 'planned'
        result['_write'] = (resolved, unit, internal_units, tolerance,
                            previous, target, converted)
    return result


def _parameter_same_target(left, right):
    if left is right or left == right:
        return True
    if hasattr(left, 'Id') and hasattr(right, 'Id'):
        return _parameter_id_value(left.Id) == _parameter_id_value(right.Id)
    return False


def apply_parameter_write(plan):
    if plan['status'] != 'planned':
        return plan
    resolved, unit, internal_units, tolerance, previous, target, converted = plan['_write']
    doc, element, scope, selector, api = resolved['_context']
    if not doc.IsModifiable:
        raise ValueError('A caller-owned transaction is required')
    current = resolve_parameter(doc, element, scope, selector, api)
    result = dict((key, value) for key, value in plan.items() if key != '_write')
    result['status'] = 'stale_plan'
    storage = resolved['storage']
    if (current['status'] != 'resolved' or not current['writable'] or
            not _parameter_same_target(resolved['owner'], current['owner']) or
            not _parameter_same_target(resolved['parameter'], current['parameter']) or
            current['storage'] != storage or current['_data_type'] != resolved['_data_type']):
        return result
    current_value = read_parameter(current, unit, internal_units)['readback']
    result['readback'] = current_value
    if not _parameter_equal(storage, current_value, previous, tolerance):
        return result
    accepted = current['parameter'].Set(converted)
    readback = read_parameter(current, unit, internal_units)['readback']
    result.update({'owner': current['owner'], 'parameter': current['parameter'],
                   'readback': readback,
                   'changed': not _parameter_equal(storage, current_value, readback, tolerance)})
    result['status'] = ('changed' if accepted and
                        _parameter_equal(storage, readback, target, tolerance)
                        else 'verification_failed')
    return result
```

## Adaptation and limits

Name lookup rejects duplicate localized names. Prefer BIP or a shared parameter GUID. GUIDs require .NET System. Pass compatible units explicitly and supply numeric values independently of formatted display strings. Type writes affect all instances of that type and require deliberate caller policy. Keep resolution and plan records in memory within the same document and execution context. Treat the records as immutable and resolve again after a stale plan. The caller owns transaction start, commit and rollback. Native worksharing ownership and formula constraints remain host validation concerns.

## Verification

Native validation pending. Offline mocks exercise ambiguous name resolution, explicit type scope, read-only/unchanged/planned writes, unit conversions, changed/readback rejection, unsupported storage, missing transaction, exact integer validation, document ownership, 64-bit ID access and nonfinite conversion/readback rejection. They do not validate live Forge type IDs, .NET GUID overload binding or worksharing.

## Provenance

Adapted from [CFD parameter fill at 6f6ff374](https://github.com/Krankort224/CFD-modeling/blob/6f6ff37416a4145313737cb9c23a311d3e8ebedb/tools/py/20_VRU_FillParameters.py), `get_data_type_text`, `get_unit_type_text`, `to_internal_value`, `from_internal_value`, `values_equal`, and its parameter write/readback loop. Replaced parameter-name unit rules and `LookupParameter` with explicit scope, unique selector resolution, compatible unit validation and caller-controlled transactions.

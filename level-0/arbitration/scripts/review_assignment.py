#!/usr/bin/env python3
"""Review a work order for a separate working chat over UTF-8 JSON.

show:   {"source": "...", "amendments": [], "recipient": "...", "assignment": "..."}
decide: {"packet": <show.packet>, "digest": <show.digest>,
         "comparison": <four assessments>, "reason": "...", "decision": "send"|"revise"}

For each of goal, drift, authority and context, supply {"ok": true|false, "reason": "..."}.
The arbiter supplies these judgments and sends the reviewed text. The digest
identifies the exact packet. It is neither a signature nor a record of delivery.
"""
import argparse
import hashlib
import json
import sys


FIELDS = {'source', 'amendments', 'recipient', 'assignment'}
QUESTIONS = {
    'goal': 'Which part of the current requested result will this assignment deliver?',
    'drift': 'Does the draft preserve the scope, required approach and acceptance criteria? Identify any departure.',
    'authority': 'Which grant covers the recipient, proposed actions and their effects?',
    'context': 'Can the recipient act using the available sources, constraints, check and return route?',
}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def packet_valid(packet):
    if not isinstance(packet, dict) or set(packet) != FIELDS:
        raise ValueError('packet must contain exactly source, amendments, recipient, assignment')
    if not all(nonempty(packet[key]) for key in ('source', 'recipient', 'assignment')):
        raise ValueError('source, recipient and assignment must be nonempty strings')
    if not isinstance(packet['amendments'], list) or not all(nonempty(x) for x in packet['amendments']):
        raise ValueError('amendments must be an ordered array of nonempty strings (or [])')
    return packet


def digest(packet):
    serialized = json.dumps(packet, ensure_ascii=True, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(serialized.encode('ascii')).hexdigest()


def check_comparison(comparison):
    if not isinstance(comparison, dict) or comparison.keys() != QUESTIONS.keys():
        raise ValueError('comparison needs an assessment for each of goal, drift, authority, context')
    for name, assessment in comparison.items():
        if not isinstance(assessment, dict) or set(assessment) != {'ok', 'reason'}:
            raise ValueError(f'{name} requires exactly ok and reason')
        if not isinstance(assessment['ok'], bool) or not nonempty(assessment['reason']):
            raise ValueError(f'{name} requires a boolean ok and a nonempty reason')


def run(mode, data):
    if mode == 'show':
        packet = packet_valid(data)
        return {'packet': packet, 'digest': digest(packet), 'questions': QUESTIONS,
                'instruction': 'Compare the exact draft and recipient with the source and ordered amendments. '
                               'Mark each check ok only when it passes. Record a reason for each.'}
    if not isinstance(data, dict) or set(data) != {'packet', 'digest', 'comparison', 'reason', 'decision'}:
        raise ValueError('decide requires exactly packet, digest, comparison, reason, decision')
    packet = packet_valid(data['packet'])
    if not isinstance(data['digest'], str) or digest(packet) != data['digest']:
        raise ValueError('packet changed or digest does not match; review again')
    comparison = data['comparison']
    check_comparison(comparison)
    if not nonempty(data['reason']):
        raise ValueError('decision reason must be a nonempty string')
    if data['decision'] not in ('send', 'revise'):
        raise ValueError('decision must be send or revise')
    failed = [name for name, assessment in comparison.items() if not assessment['ok']]
    if data['decision'] == 'send' and failed:
        raise ValueError('send requires every assessment to pass; revise: ' + ', '.join(failed))
    return {'packet': packet, 'digest': data['digest'], 'comparison': comparison,
            'reason': data['reason'], 'decision': data['decision'],
            'ready': data['decision'] == 'send',
            'notice': 'The arbiter owns these judgments and the actual dispatch to the reviewed recipient.'}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate JSON field: {key!r}')
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('mode', choices=('show', 'decide'))
    args = parser.parse_args()
    try:
        data = json.loads(sys.stdin.buffer.read().decode('utf-8'), object_pairs_hook=unique_object)
        result = run(args.mode, data)
        out = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
        sys.stdout.buffer.write(out.encode('utf-8'))
    except (UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())

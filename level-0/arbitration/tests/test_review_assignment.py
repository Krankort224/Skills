import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'review_assignment.py'
PACKET = {'source': 'Построй мост', 'amendments': ['Без стали', 'Только расчёт'],
          'recipient': 'Engineer', 'assignment': 'Рассчитать деревянный мост. Вернуть расчёт в этот чат.\n'}


def invoke(mode, value):
    return subprocess.run([sys.executable, str(SCRIPT), mode],
                          input=json.dumps(value, ensure_ascii=False).encode('utf-8'),
                          capture_output=True, timeout=10)


def reviewed(packet=PACKET):
    result = invoke('show', packet)
    if result.returncode:
        raise AssertionError(result.stderr.decode())
    return json.loads(result.stdout)


def decision(show, value='send'):
    return {'packet': show['packet'], 'digest': show['digest'],
            'comparison': {
                'goal': {'ok': True, 'reason': 'Исполнитель вернёт расчёт моста.'},
                'drift': {'ok': True, 'reason': 'Поправки учтены, строительство исключено.'},
                'authority': {'ok': True, 'reason': 'Пользователь поручил расчёт.'},
                'context': {'ok': True, 'reason': 'У инженера есть исходные данные и адрес возврата.'},
            },
            'reason': 'Поручение в пределах задачи.', 'decision': value}


class AssignmentReviewTests(unittest.TestCase):
    def test_round_trip_preserves_unicode_and_exact_payload(self):
        show = reviewed()
        self.assertEqual(show['packet'], PACKET)
        self.assertEqual(set(show['questions']), {'goal', 'drift', 'authority', 'context'})
        result = invoke('decide', decision(show))
        self.assertEqual(result.returncode, 0, result.stderr)
        final = json.loads(result.stdout)
        self.assertEqual(final['packet'], PACKET)
        self.assertEqual(final['decision'], 'send')
        self.assertTrue(final['ready'])
        self.assertEqual(final['comparison'], decision(show)['comparison'])

    def test_any_changed_field_or_amendment_order_rejected(self):
        show = reviewed()
        for field in ('source', 'recipient', 'assignment', 'amendments'):
            with self.subTest(field=field):
                data = decision(copy.deepcopy(show))
                if field == 'amendments':
                    data['packet'][field].reverse()
                else:
                    data['packet'][field] += '!'
                result = invoke('decide', data)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(b'packet changed', result.stderr)

    def test_revise_and_fresh_review(self):
        show = reviewed(dict(PACKET, assignment='Закупить сталь для моста.'))
        data = decision(show, 'revise')
        for name in ('drift', 'authority'):
            data['comparison'][name] = {'ok': False, 'reason': 'Закупка стали выходит за рамки расчёта.'}
        result = json.loads(invoke('decide', data).stdout)
        self.assertFalse(result['ready'])
        next_show = reviewed(PACKET)
        self.assertNotEqual(show['digest'], next_show['digest'])
        self.assertTrue(json.loads(invoke('decide', decision(next_show)).stdout)['ready'])

    def test_failed_or_unresolved_check_blocks_send(self):
        show = reviewed()
        for name in decision(show)['comparison']:
            with self.subTest(name=name):
                data = decision(show)
                data['comparison'][name] = {'ok': False, 'reason': 'Данных недостаточно.'}
                rejected = invoke('decide', data)
                self.assertEqual(rejected.returncode, 2)
                self.assertIn(name.encode(), rejected.stderr)
                self.assertEqual(rejected.stdout, b'')

    def test_new_amendment_and_whitespace_change_invalidate_review(self):
        for field, value in (('assignment', PACKET['assignment'].rstrip()),
                             ('amendments', PACKET['amendments'] + ['Только пояснительная записка'])):
            with self.subTest(field=field):
                data = decision(reviewed())
                data['packet'][field] = value
                self.assertEqual(invoke('decide', data).returncode, 2)

    def test_missing_and_invalid_inputs(self):
        for field in ('source', 'recipient', 'assignment'):
            bad = copy.deepcopy(PACKET)
            bad[field] = '   '
            self.assertNotEqual(invoke('show', bad).returncode, 0)
        for amendments in (None, [''], 'new'):
            bad = dict(PACKET, amendments=amendments)
            self.assertNotEqual(invoke('show', bad).returncode, 0)
        self.assertNotEqual(invoke('show', dict(PACKET, extra='ignored?')).returncode, 0)
        for field, value in (('comparison', 'previous free-form comparison'), ('reason', ' '),
                             ('decision', 'yes'), ('digest', 'wrong')):
            bad = decision(reviewed())
            bad[field] = value
            self.assertNotEqual(invoke('decide', bad).returncode, 0)

    def test_missing_and_ambiguous_assessments(self):
        show = reviewed()
        for invalid in ({'ok': 1, 'reason': 'checked'}, {'ok': 'false', 'reason': 'unclear'},
                        {'ok': True, 'reason': '  '}, {'ok': True}, None):
            with self.subTest(invalid=invalid):
                data = decision(show)
                data['comparison']['context'] = invalid
                self.assertEqual(invoke('decide', data).returncode, 2)
        data = decision(show)
        del data['comparison']['authority']
        self.assertEqual(invoke('decide', data).returncode, 2)
        data['comparison']['budget'] = {'ok': True, 'reason': 'checked'}
        self.assertEqual(invoke('decide', data).returncode, 2)

    def test_duplicate_names_are_rejected_at_the_cli(self):
        raw = json.dumps(decision(reviewed())).replace('"ok": true', '"ok": false, "ok": true', 1)
        result = subprocess.run([sys.executable, str(SCRIPT), 'decide'], input=raw.encode('utf-8'),
                                capture_output=True, timeout=10)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b'duplicate JSON field', result.stderr)
        self.assertEqual(result.stdout, b'')

    def test_no_amendments_and_optional_revision(self):
        show = reviewed(dict(PACKET, amendments=[]))
        result = invoke('decide', decision(show, 'revise'))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(json.loads(result.stdout)['ready'])


if __name__ == '__main__':
    unittest.main()

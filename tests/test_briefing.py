import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from briefing import ROOT, select_sources, timestamp, parse_model_output

class EvidenceSelection(unittest.TestCase):
    def setUp(self):
        self.base = ROOT / 'fixtures'
        self.data = json.loads((self.base / 'practice.json').read_text())
        self.now = timestamp('2026-10-27T19:00:00+08:00')

    def test_morning_selects_latest_occurred_class_not_future_plan(self):
        got = select_sources(self.data, 'morning', self.now, self.base)
        self.assertEqual([s['id'] for s in got], ['git-lesson'])
        self.assertIn('git commit', got[0]['content'])

    def test_homework_selects_relevant_older_class(self):
        got = select_sources(self.data, 'pre-evening', self.now, self.base)
        self.assertEqual([s['id'] for s in got], ['oop-lesson'])
        self.assertIn('super().__init__()', got[0]['content'])

    def test_other_course_is_not_evidence(self):
        self.data['sources'][1]['course'] = 'Different course'
        got = select_sources(self.data, 'morning', self.now, self.base)
        self.assertEqual([s['id'] for s in got], ['oop-lesson'])

    def test_missing_record_returns_no_invented_record(self):
        self.data['sources'] = []
        self.assertEqual(select_sources(self.data, 'morning', self.now, self.base), [])

    def test_refuses_source_outside_approved_directory(self):
        self.data['sources'][1]['path'] = '../AGENTS.md'
        with self.assertRaises(ValueError):
            select_sources(self.data, 'morning', self.now, self.base)

    def test_rejects_unconfirmed_course(self):
        self.data['confirmed_courses'] = []
        with self.assertRaises(ValueError):
            select_sources(self.data, 'morning', self.now, self.base)

    def test_naive_time_rejected(self):
        with self.assertRaises(ValueError): timestamp('2026-10-27T19:00:00')

    def test_success_exit_without_text_is_not_success(self):
        with self.assertRaises(ValueError):
            parse_model_output('{"type":"step_start"}')

if __name__ == '__main__': unittest.main()

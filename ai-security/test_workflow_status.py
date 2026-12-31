import tempfile
import unittest
from pathlib import Path
from workflow_status import update_status, read_status

class WorkflowStatusTests(unittest.TestCase):
    def test_write_and_read(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'nested'/'status.json'
            update_status(p, 'article_monitor', 'passed', ['7 tests passed'])
            self.assertEqual(read_status(p)['tasks']['article_monitor']['status'], 'passed')
            self.assertEqual(read_status(p)['tasks']['article_monitor']['evidence'], ['7 tests passed'])
    def test_multiple_tasks_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'status.json'
            update_status(p, 'a', 'passed')
            update_status(p, 'b', 'blocked')
            self.assertEqual(len(read_status(p)['tasks']), 2)
    def test_invalid_status_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                update_status(Path(d)/'status.json', 'a', 'done')
    def test_status_read_does_not_mutate(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'status.json'
            update_status(p, 'a', 'running')
            before = p.read_bytes()
            read_status(p)
            self.assertEqual(p.read_bytes(), before)

if __name__ == '__main__':
    unittest.main()

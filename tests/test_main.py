import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from main import run

class ProjectTests(unittest.TestCase):
    def test_case_01(self):
        actual=run({'duration_ms': 1000, 'speech_intervals': [[100, 400], [300, 600], [800, 900]]})
        for key,value in {'speech_ms': 600, 'longest_pause_ms': 200, 'silence_intervals': [[0, 100], [600, 800], [900, 1000]]}.items():
            self.assertEqual(actual[key],value)
    def test_case_02(self):
        actual=run({'duration_ms': 10, 'speech_intervals': []})
        for key,value in {'silence_ms': 10, 'longest_pause_ms': 10}.items():
            self.assertEqual(actual[key],value)
    def test_case_03(self):
        actual=run({'duration_ms': 10, 'speech_intervals': [[0, 10]]})
        for key,value in {'silence_ms': 0}.items():
            self.assertEqual(actual[key],value)
    def test_case_04(self):
        actual=run({'duration_ms': 10, 'speech_intervals': [[5, 10], [0, 5]]})
        for key,value in {'speech_ms': 10}.items():
            self.assertEqual(actual[key],value)
    def test_case_05(self):
        with self.assertRaises(ValueError):
            run({'duration_ms': 10, 'speech_intervals': [[1, 11]]})
    def test_case_06(self):
        with self.assertRaises(ValueError):
            run({'duration_ms': 10, 'speech_intervals': [[2, 2]]})
    def test_case_07(self):
        with self.assertRaises(ValueError):
            run({'duration_ms': 0, 'speech_intervals': []})
    def test_cli_example(self):
        result=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True,timeout=15)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(json.loads(result.stdout),json.loads(Path('examples/output.json').read_text()))

    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as d:
            bad=Path(d)/'invalid.json'; bad.write_text('{')
            result=subprocess.run([sys.executable,'main.py',str(bad)],capture_output=True,text=True,timeout=15)
            self.assertEqual(result.returncode,2)
            self.assertIn('Invalid input',result.stderr)

import unittest
import tempfile
from pathlib import Path
import opendevkit as d

class TestUtilities(unittest.TestCase):
    def test_json(self):
        self.assertEqual(d.format_json('{"a":1}'), '{\n  "a": 1\n}')
    def test_invalid_json(self):
        with self.assertRaises(ValueError):
            d.format_json('{')
    def test_password(self):
        self.assertEqual(len(d.password(32)), 32)
    def test_short_password(self):
        with self.assertRaises(ValueError):
            d.password(5)
    def test_base64(self):
        self.assertEqual(d.decode(d.encode('Merhaba dünya')), 'Merhaba dünya')
    def test_invalid_base64(self):
        with self.assertRaises(ValueError):
            d.decode('!!!')
    def test_hash(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / 'sample.txt'
            p.write_bytes(b'abc')
            self.assertEqual(d.sha256(p), 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')

if __name__ == '__main__':
    unittest.main()

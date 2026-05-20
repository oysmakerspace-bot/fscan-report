import unittest
from pathlib import Path
import os
import shutil
from fsize_crc.cli import calculate_crc32, get_file_info

class TestFsizeCrc(unittest.TestCase):
    def setUp(self):
        self.test_dir = Path("test_data")
        self.test_dir.mkdir(exist_ok=True)
        self.test_file = self.test_dir / "test.txt"
        # Use write_bytes to avoid potential newline issues on different OS
        self.test_file.write_bytes(b"hello")

    def tearDown(self):
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)

    def test_calculate_crc32(self):
        crc = calculate_crc32(self.test_file)
        # crc32 of "hello" is 3610a686
        self.assertEqual(crc, "3610a686")

    def test_get_file_info(self):
        size, crc = get_file_info(self.test_file)
        self.assertEqual(size, 5)
        self.assertEqual(crc, "3610a686")

if __name__ == "__main__":
    unittest.main()

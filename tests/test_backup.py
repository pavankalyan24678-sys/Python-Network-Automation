import tempfile
import unittest
from pathlib import Path
from backup import backup, safe_hostname
class BackupTests(unittest.TestCase):
 def test_backup(self):
  with tempfile.TemporaryDirectory() as td:
   self.assertEqual(len(backup(output_dir=Path(td))), 2)
 def test_path_rejection(self):
  with self.assertRaises(ValueError): safe_hostname("../private")
if __name__=="__main__": unittest.main()

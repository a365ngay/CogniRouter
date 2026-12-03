import tempfile, unittest, subprocess, sys, shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from snapshot import capture
from engine import run
@unittest.skipUnless(shutil.which('git'),'git required')
class SnapshotTests(unittest.TestCase):
    def test_real_repo(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td); subprocess.run(['git','init','-q',td],check=True)
            (p/'tracked.txt').write_text('original'); subprocess.run(['git','-C',td,'add','tracked.txt'],check=True)
            (p/'tracked.txt').write_text('user pre-existing edit'); before=capture(p)
            (p/'tracked.txt').write_text('new edit'); (p/'extra.txt').write_text('new untracked'); after=capture(p)
            result=run({'before':before,'after':after,'allow':['tracked.txt']})
            self.assertEqual(result['flagged'],[{'path':'extra.txt','status':'OUT_OF_SCOPE'}]); self.assertEqual((p/'tracked.txt').read_text(),'new edit')
    def test_ignored_and_symlink(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td); subprocess.run(['git','init','-q',td],check=True)
            (p/'.gitignore').write_text('ignored.txt\n'); (p/'ignored.txt').write_text('not captured')
            try: (p/'link').symlink_to(p/'.gitignore')
            except (OSError, NotImplementedError): self.skipTest('symlinks not permitted on this OS/account')
            out=capture(p); self.assertNotIn('ignored.txt',out['files']); self.assertNotIn('link',out['files']); self.assertTrue(out['warnings'])

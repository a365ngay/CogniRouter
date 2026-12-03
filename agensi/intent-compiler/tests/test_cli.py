import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
BOM = b"\xef\xbb\xbf"
VI_INPUT = {'objective': 'Thêm chức năng đặt lại mật khẩu', 'requirements': [{'id': 'R1', 'text': 'Đặt lại qua email đã xác minh', 'priority': 'must', 'source': 'explicit', 'acceptance': ['Mã hết hạn bị từ chối']}]}


class CliPortabilityTests(unittest.TestCase):
    """The CLI must behave the same on Windows, macOS and Linux, whatever the console code page."""

    def run_cli(self, data):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "input.json"
            f.write_bytes(data)
            env = {k: v for k, v in os.environ.items() if k not in ("PYTHONIOENCODING", "PYTHONUTF8")}
            return subprocess.run([sys.executable, str(SKILL / "scripts" / "engine.py"), str(f)],
                                  capture_output=True, env=env, timeout=60)

    def test_bom_and_crlf_input(self):
        demo = (SKILL / "examples" / "demo-input.json").read_bytes().replace(b"\r\n", b"\n")
        out = self.run_cli(BOM + demo.replace(b"\n", b"\r\n"))
        self.assertEqual(out.returncode, 0, out.stderr.decode("utf-8", "replace"))
        json.loads(out.stdout.decode("utf-8"))

    def test_vietnamese_output_is_utf8(self):
        out = self.run_cli(json.dumps(VI_INPUT, ensure_ascii=False).encode("utf-8"))
        self.assertEqual(out.returncode, 0, out.stderr.decode("utf-8", "replace"))
        text = out.stdout.decode("utf-8")
        json.loads(text)
        self.assertRegex(text, "[\u00c0-\u1ef9]")

    def test_malformed_input_exits_2(self):
        out = self.run_cli(BOM + b"{")
        self.assertEqual(out.returncode, 2)
        self.assertIn("error", json.loads(out.stderr.decode("utf-8")))


if __name__ == "__main__":
    unittest.main()

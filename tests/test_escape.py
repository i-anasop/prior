"""Regression tests for the name-escaping fix (pull request #1)."""
import json
import pathlib
import re
import shutil
import subprocess

import pytest

SRC = (pathlib.Path(__file__).resolve().parent.parent / "src" / "index.template.html").read_text(encoding="utf-8")
PAYLOADS = ['<img src=x onerror="alert(1)">', '"><script>alert(1)</script>', "'&\"<b>bold</b>", "<svg onload=alert(1)>"]


@pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")
def test_esc_neutralises_html():
    func = re.search(r"const esc=(.*?),N=\(\)=>", SRC).group(1)
    script = f"const esc={func};console.log(JSON.stringify({json.dumps(PAYLOADS)}.map(esc)))"
    out = json.loads(subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout)
    for value in out:
        assert not re.search(r"[<>\"']", value), value


def test_name_is_never_interpolated_raw():
    for m in re.finditer(r"\$\{N\(\)\}", SRC):
        assert SRC[m.start() - 19:m.start()] == "Prior estimate for ", "raw N() outside the clipboard text"
    assert not re.search(r"\]\(N\(\)\)|\.q\(N\(\)\)", SRC)

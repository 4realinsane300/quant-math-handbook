"""Every worked example in chapters/ must run, and its printed output must match what the docs show."""
import contextlib, io, pathlib, re, sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_docs import run  # noqa: E402

PAIRS = []
for d in sorted((ROOT / "chapters").glob("*.md")):
    for i, (code, shown) in enumerate(re.findall(r"```python\n(.*?)```\n\n```text\n(.*?)\n```", d.read_text(), re.S)):
        PAIRS.append((d.name, i, code, shown))


def test_sixty_examples():
    assert len(PAIRS) == 60


@pytest.mark.parametrize("doc,i,code,shown", PAIRS, ids=[f"{d}#{i}" for d, i, _, _ in PAIRS])
def test_example_output_matches_docs(doc, i, code, shown):
    assert run(code.replace("import qmh\n", "", 1)) == shown

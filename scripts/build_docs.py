"""Generate chapters/*.md and data/formulas.{json,csv} from scripts/catalog.py.
Every worked example is executed and its real output is written into the docs."""
import contextlib, csv, io, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import numpy as np  # noqa: E402
import qmh  # noqa: E402
from catalog import CHAPTERS, F  # noqa: E402

np.set_printoptions(precision=4, suppress=True)


def run(code):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile("import qmh\n" + code, "<example>", "exec"), {})
    out = buf.getvalue().strip()
    lines = []
    for ln in out.splitlines():
        try:
            parts = []
            for tok in ln.replace("(", " ( ").replace(")", " ) ").replace(",", " , ").split():
                try:
                    v = float(tok)
                    parts.append(f"{v:.6g}" if ("." in tok and len(tok) > 8) or "e" in tok.lower() else tok)
                except ValueError:
                    parts.append(tok)
            lines.append(" ".join(parts).replace(" ( ", "(").replace("( ", "(").replace(" )", ")").replace(" ,", ","))
        except Exception:
            lines.append(ln)
    return "\n".join(lines)


def slug(s):
    return "".join(c for c in s.lower().replace(" ", "-") if c.isalnum() or c == "-")


def main():
    (ROOT / "chapters").mkdir(exist_ok=True)
    rows, n = [], 0
    for ci, (key, title, intro) in enumerate(CHAPTERS, 1):
        items = [f for f in F if f["ch"] == key]
        assert len(items) == 5, (key, len(items))
        toc, body = [], []
        for j, f in enumerate(items, 1):
            n += 1
            num = f"{ci}.{j}"
            out = run(f["ex"])
            fns = ", ".join(f"`qmh.{x.strip()}`" for x in f["fn"].split(","))
            toc.append(f"{num} [{f['name']}](#{slug(num + ' ' + f['name'])})")
            body.append(f"""## {num} {f['name']}

$$
{f['tex']}
$$

**In plain English.** {f['plain']}

**Worked example.**

```python
import qmh
{f['ex']}
```

```text
{out}
```

**Where it's used.** {f['used']} → [quant-strategies-playbook]({f['link']})

<details>
<summary><b>Interview question:</b> {f['q']}</summary>

{f['a']}

</details>

Function: {fns}

---
""")
            rows.append(dict(id=num, chapter=title, name=f["name"], formula=f["tex"], plain_english=f["plain"],
                             functions=f["fn"], example_code=f["ex"], example_output=out, used_in=f["used"],
                             interview_question=f["q"], answer=f["a"]))
        prev_l = f"[← {CHAPTERS[ci-2][1]}]({ci-1:02d}-{CHAPTERS[ci-2][0]}.md)" if ci > 1 else "[← README](../README.md)"
        next_l = f"[{CHAPTERS[ci][1]} →]({ci+1:02d}-{CHAPTERS[ci][0]}.md)" if ci < len(CHAPTERS) else "[README →](../README.md)"
        (ROOT / "chapters" / f"{ci:02d}-{key}.md").write_text(
            f"# Chapter {ci} · {title}\n\n> {intro}\n\n" + "  \n".join(toc) + "\n\n---\n\n" + "\n".join(body) + f"\n{prev_l} · {next_l}\n")
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "formulas.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False))
    with open(ROOT / "data" / "formulas.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("written", n, "formulas")


if __name__ == "__main__":
    main()

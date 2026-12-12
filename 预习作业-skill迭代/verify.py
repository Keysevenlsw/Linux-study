from pathlib import Path
import re
import difflib

base = Path(__file__).resolve().parent

def read(name):
    return (base / name).read_text(encoding="utf-8-sig")

def check_images(name):
    paths = re.findall(r"!\[.*?\]\((.*?)\)", read(name))
    assert paths, name
    for path in paths:
        assert (base / name).parent.joinpath(path).is_file(), path
    return len(paths)

assert check_images("handmade/homework1.md") == 9
for i, term in enumerate(["PID", "start_kernel", "write", "sysenter", "copy_process", "execve", "switch_to"], 1):
    src = base / f"skill/v{i}/source"
    assert read(src / "SKILL.md").startswith("---")
    assert read(f"feedback/v{i}-to-v{i+1}.md")
    out = f"output/v{i}/"
    first, last = out + "generated.md", out + "human-edited.md"
    check_images(first)
    count = check_images(last)
    assert term in read(first) and term in read(last), term
    assert "[归档批注" in read(last)
    clean = re.sub(r"\n> \[归档批注.*?\n", "", read(last), count=1)
    diff = list(difflib.unified_diff(read(first).splitlines(), clean.splitlines(), n=0))[2:]
    print(i, len(list((src / "references").glob("*.md"))), count,
          sum(x.startswith("+") for x in diff), sum(x.startswith("-") for x in diff))

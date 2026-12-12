"""检查实验报告的插图和本周指定术语。"""
from pathlib import Path
import sys
import re

def inspect_report(path, term):
    text = path.read_text(encoding="utf-8-sig")
    images = re.findall(r"!\[.*?\]\((.*?)\)", text)
    issues = [] if images else ["no images"]
    for image in images:
        if not (path.parent/image).is_file():
            issues.append("missing image: " + image)
    if term not in re.sub(r"!\[.*?\]\(.*?\)", "", text):
        issues.append("missing term: " + term)
    return issues

if __name__ == "__main__":
    errors = inspect_report(Path(sys.argv[1]), sys.argv[2])
    print("\n".join(errors) or "OK")
    sys.exit(bool(errors))

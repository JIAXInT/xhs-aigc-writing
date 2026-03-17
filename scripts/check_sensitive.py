import argparse
import json
import re
from pathlib import Path


def load_wordlist(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return data


def find_hits(text, categories):
    hits = []
    for cat in categories:
        cname = cat.get("name")
        severity = cat.get("severity", "medium")
        for t in cat.get("terms", []):
            term = t.get("term")
            if not term:
                continue
            suggest = t.get("suggest", "")
            # simple substring match with positions
            for m in re.finditer(re.escape(term), text):
                hits.append({
                    "term": term,
                    "start": m.start(),
                    "end": m.end(),
                    "category": cname,
                    "severity": severity,
                    "suggest": suggest
                })
    return hits


def render_md(hits):
    if not hits:
        return "未命中敏感词。"
    lines = ["| 词 | 类别 | 严重度 | 建议替换 | 位置 |", "|---|---|---|---|---|"]
    for h in hits:
        pos = f"{h['start']}-{h['end']}"
        lines.append(f"| {h['term']} | {h['category']} | {h['severity']} | {h['suggest']} | {pos} |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", help="text content")
    ap.add_argument("--text-file", help="path to text file")
    ap.add_argument("--wordlist", default=str(Path(__file__).resolve().parents[1] / "references" / "wordlist_base.json"))
    ap.add_argument("--format", choices=["json", "md", "text"], default="md")
    args = ap.parse_args()

    if not args.text and not args.text_file:
        raise SystemExit("Provide --text or --text-file")

    text = args.text
    if args.text_file:
        text = Path(args.text_file).read_text(encoding="utf-8")

    data = load_wordlist(Path(args.wordlist))
    hits = find_hits(text, data.get("categories", []))

    if args.format == "json":
        print(json.dumps({"hits": hits, "count": len(hits)}, ensure_ascii=False, indent=2))
    elif args.format == "text":
        if not hits:
            print("未命中敏感词。")
        else:
            for h in hits:
                print(f"[{h['severity']}] {h['term']} ({h['category']}) -> {h['suggest']} @ {h['start']}-{h['end']}")
    else:
        print(render_md(hits))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""board-talk の「パターン」を登録・一覧・表示・削除・読み込みする。

呼ぶのは利用者ではなく、利用者のエージェント（Claude）。
入出力は JSON。必須の項目が欠けていれば保存しない。
"""
import argparse
import json
import os
import sys
from pathlib import Path

REQUIRED = ("name", "when", "how")
SCOPES = ("user", "project")


def dirs(data_dir):
    """置き場所を返す。project が user より優先。"""
    if not data_dir or "${" in data_dir:
        data_dir = str(Path.home() / ".board-talk")
    return {
        "project": Path.cwd() / ".claude" / "board-talk" / "patterns",
        "user": Path(data_dir).expanduser() / "patterns",
    }


def check(obj):
    """パターンとして正しければ None、だめなら理由を返す。"""
    if not isinstance(obj, dict):
        return {"error": "not_an_object"}
    missing = [k for k in REQUIRED if not isinstance(obj.get(k), str) or not obj[k].strip()]
    if missing:
        return {"error": "missing_field", "fields": missing}
    name = obj["name"].strip()
    if name.startswith(".") or any(c in name for c in '/\\:\0\n'):
        return {"error": "invalid_name", "name": name}
    return None


def read_all(d):
    """(有効なパターンのリスト, 壊れたファイルのリスト)。同じ名前は project を優先。"""
    good, bad, seen = [], [], set()
    for scope in ("project", "user"):
        folder = d[scope]
        if not folder.is_dir():
            continue
        for f in sorted(folder.glob("*.json")):
            try:
                obj = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                bad.append({"path": str(f), "error": "not_json"})
                continue
            problem = check(obj)
            if problem:
                bad.append({"path": str(f), **problem})
                continue
            name = obj["name"].strip()
            if name in seen:
                continue
            seen.add(name)
            good.append({"name": name, "when": obj["when"].strip(), "how": obj["how"].strip(),
                         "scope": scope, "path": str(f)})
    return good, bad


def out(obj, code=0):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


def cmd_register(d, args):
    try:
        obj = json.loads(args.json if args.json is not None else sys.stdin.read())
    except Exception:
        out({"ok": False, "error": "not_json"}, 1)
    problem = check(obj)
    if problem:
        out({"ok": False, **problem}, 1)
    scope = obj.get("scope", "user")
    if scope not in SCOPES:
        out({"ok": False, "error": "invalid_scope", "allowed": list(SCOPES)}, 1)
    name = obj["name"].strip()
    path = d[scope] / f"{name}.json"
    if path.exists() and obj.get("overwrite") is not True:
        try:
            current = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            current = None
        out({"ok": False, "error": "already_exists", "path": str(path), "current": current}, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = {k: obj[k].strip() for k in REQUIRED}
    path.write_text(json.dumps(body, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    out({"ok": True, "path": str(path), "scope": scope})


def cmd_list(d, args):
    good, bad = read_all(d)
    out({"ok": True, "patterns": [{k: p[k] for k in ("name", "when", "scope", "path")} for p in good],
         "broken": bad})


def cmd_show(d, args):
    good, _ = read_all(d)
    for p in good:
        if p["name"] == args.name:
            out({"ok": True, **p})
    out({"ok": False, "error": "not_found", "name": args.name}, 1)


def cmd_remove(d, args):
    if args.scope not in SCOPES:
        out({"ok": False, "error": "invalid_scope", "allowed": list(SCOPES)}, 1)
    path = d[args.scope] / f"{args.name}.json"
    if not path.exists():
        out({"ok": False, "error": "not_found", "path": str(path)}, 1)
    path.unlink()
    out({"ok": True, "removed": str(path)})


def cmd_load(d, args):
    """スキルの読み込み時に差し込む文。失敗しても必ず 0 で終わる。"""
    try:
        good, bad = read_all(d)
    except Exception:
        print("（パターンの読み込みに失敗した。パターンなしで進める）")
        return
    if not good:
        print("（登録されているパターンはない）")
    for p in good:
        print(f"### {p['name']}")
        print(f"いつ使う：{p['when']}")
        print(p["how"])
        print()
    for b in bad:
        print(f"（壊れていて読み込まなかったパターン：{b['path']} 理由：{b['error']}）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=os.environ.get("CLAUDE_PLUGIN_DATA", ""))
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("register"); g.add_argument("json", nargs="?", help="パターンの JSON。省くと標準入力から読む")
    sub.add_parser("list")
    s = sub.add_parser("show"); s.add_argument("name")
    r = sub.add_parser("remove"); r.add_argument("name"); r.add_argument("scope")
    sub.add_parser("load")
    args = ap.parse_args()
    d = dirs(args.data_dir)
    {"register": cmd_register, "list": cmd_list, "show": cmd_show,
     "remove": cmd_remove, "load": cmd_load}[args.cmd](d, args)


if __name__ == "__main__":
    main()

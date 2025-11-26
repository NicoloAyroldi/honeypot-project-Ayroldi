# Questo script legge un cowrie.json reale e produce un output con IP “finti”!

import json, re, sys, hashlib

RFC5737_BLOCKS = ["192.0.2.", "198.51.100.", "203.0.113."]

def fake_ip(real_ip: str) -> str:
    h = hashlib.sha256(real_ip.encode()).hexdigest()
    block = RFC5737_BLOCKS[int(h[0], 16) % len(RFC5737_BLOCKS)]
    last = int(h[1:3], 16)  # 0-255
    return f"{block}{last}"

def sanitize_obj(obj: dict) -> dict:

    def repl_ip(match):
        return fake_ip(match.group(0))

    ip_regex = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
    out = {}
    for k, v in obj.items():
        if isinstance(v, str):
            out[k] = ip_regex.sub(repl_ip, v)
        else:
            out[k] = v
    if "src_ip" in out and isinstance(out["src_ip"], str):
        out["src_ip"] = fake_ip(out["src_ip"])
    return out

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 sanitize_cowrie_json.py /path/to/cowrie.json output_sanitized.jsonl")
        sys.exit(1)

    src, dst = sys.argv[1], sys.argv[2]
    with open(src, "r", encoding="utf-8", errors="ignore") as fin, open(dst, "w", encoding="utf-8") as fout:
        for line in fin:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                fout.write(json.dumps(sanitize_obj(obj), ensure_ascii=False) + "\n")
            except json.JSONDecodeError:
                continue

    print(f"Sanitized sample written to: {dst}")

if __name__ == "__main__":
    main()

"""Read a Supabase MCP result file (one json column) into a Python object."""
import json, re, sys
def load(path):
    raw = json.load(open(path))["result"]
    m = re.search(r"<untrusted-data-[^>]+>\s*(\[.*\])\s*</untrusted-data", raw, re.S)
    rows = json.loads(m.group(1))
    v = list(rows[0].values())[0]
    return json.loads(v) if isinstance(v, str) else v
if __name__ == "__main__":
    d = load(sys.argv[1]); json.dump(d, open(sys.argv[2], "w"))
    print({k: (len(x) if isinstance(x, list) else x) for k, x in d.items()})

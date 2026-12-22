"""Run a renderer's own table mode with reads served from a snapshot and writes recorded.

get(table, **params)  -> handler(table, params) from the lane driver
patch(table, match, body) -> appended to <lane>_patches.json, applied later with SQL
upload(...) -> the n8n webhook (up.py)
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

class Recorder:
    def __init__(self, lane):
        self.path = os.path.join(HERE, f"{lane}_patches.json")
        self.items = json.load(open(self.path)) if os.path.exists(self.path) else []
    def patch(self, table, match, body):
        self.items.append({"table": table, "match": match, "body": body})
        json.dump(self.items, open(self.path, "w"), indent=1)

def sql_literal(v):
    if v is None: return "null"
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, (int, float)): return repr(v)
    if isinstance(v, (list, dict)): return "'" + json.dumps(v).replace("'", "''") + "'::jsonb"
    return "'" + str(v).replace("'", "''") + "'"

def to_sql(items):
    out = []
    for it in items:
        sets = ", ".join(f"{k} = {sql_literal(v)}" for k, v in it["body"].items())
        conds = []
        for k, v in it["match"].items():
            op, val = v.split(".", 1)
            assert op == "eq", v
            conds.append(f"{k} = {sql_literal(int(val) if val.isdigit() and k=='id' else val)}")
        out.append(f"update {it['table']} set {sets} where {' and '.join(conds)};")
    return "\n".join(out)

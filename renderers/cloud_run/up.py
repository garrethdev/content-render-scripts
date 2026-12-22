"""Upload a finished render through the Supabase edge function render-upload. Returns the public URL."""
import os, requests, time
HERE = os.path.dirname(os.path.abspath(__file__))
FN = "https://qlcmgxgwpzmiebzxflai.supabase.co/functions/v1/render-upload"
TOKEN = os.environ["RENDER_UPLOAD_TOKEN"]

def upload(local, bucket, path, tries=6):
    for k in range(tries):
        try:
            with open(local, "rb") as fh:
                r = requests.post(FN, params={"bucket": bucket, "path": path}, headers={"x-render-token": TOKEN}, data=fh, timeout=600)
            r.raise_for_status(); b = r.json()
            assert b.get("ok"), b
            assert requests.head(b["url"], timeout=60).status_code == 200, "not readable"
            return b["url"]
        except Exception:
            if k == tries - 1: raise
            time.sleep(15 * (k + 1))

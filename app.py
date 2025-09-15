from fastapi import FastAPI
import logging, json, sys

app = FastAPI()

# simple structured logger
h = logging.StreamHandler(sys.stdout)
h.setFormatter(logging.Formatter('%(message)s'))
log = logging.getLogger("app")
log.setLevel(logging.INFO)
log.addHandler(h)

@app.get("/health")
def health():
    log.info(json.dumps({"event": "health", "ok": True}))
    return {"status": "ok"}

from fastapi import FastAPI, Header, HTTPException

from fennmoor.reports import visible

app = FastAPI(title="Fennmoor reports (synthetic)")


def tier_of(authorization: str | None) -> str:
    return "paid" if authorization == "Bearer fennmoor-demo-paid" else "free"


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/reports")
def reports(authorization: str | None = Header(default=None)):
    return visible(tier_of(authorization))


@app.get("/archive")
def archive(authorization: str | None = Header(default=None)):
    if tier_of(authorization) != "paid":
        raise HTTPException(status_code=403, detail="The archive is for paying customers.")
    return visible("paid")

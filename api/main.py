from fastapi import FastAPI

app = FastAPI(title="VM and Container Performance API")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/compute")
def compute():
    total = sum(i * i for i in range(1_000_000))
    return {"result": total}


@app.get("/memory")
def memory():
    data = [i for i in range(1_000_000)]
    return {"elements": len(data)}

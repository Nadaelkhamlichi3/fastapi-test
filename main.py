from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "hello"}


@app.get("/items")
def items():
    return [{"id": 1, "name": "a"}, {"id": 2, "name": "b"}]
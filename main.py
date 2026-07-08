from fastapi import FastAPI

app = FastAPI()


@app.get("/getcats")
def get_cats():
    return "happy cat"

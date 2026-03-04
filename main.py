from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def print_hi():
    # Use a breakpoint in the code line below to debug your script.
    return f'Hi, PyCharm'  # Press Ctrl+F8 to toggle the breakpoint.

@app.get("/products")
def get_products():
    return "all_products"
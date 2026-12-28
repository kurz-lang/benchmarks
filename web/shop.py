import html
import sqlite3

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, PlainTextResponse
from pydantic import BaseModel

db = sqlite3.connect("python.db", check_same_thread=False)
db.row_factory = sqlite3.Row
db.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, price REAL, stock INTEGER)")
db.execute("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER, count INTEGER)")
db.execute("CREATE INDEX IF NOT EXISTS products_price ON products (price)")
if db.execute("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
    db.executemany("INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
                   [(f"Product <{i}>", i * 7919 % 10000 / 100, i % 50) for i in range(1, 10001)])
db.commit()
some = [dict(row) for row in db.execute("SELECT * FROM products WHERE id <= 50 ORDER BY id")]
app = FastAPI()


class Order(BaseModel):
    product_id: int
    count: int


@app.get("/hello", response_class=PlainTextResponse)
async def hello():
    return "Hello"


@app.get("/list")
async def show_list():
    return some


@app.get("/page", response_class=HTMLResponse)
async def page():
    rows = "".join(f"<tr><td>{html.escape(p['name'])}</td><td>{p['price']:.2f}</td><td>{p['stock']}</td></tr>" for p in some)
    return f"<!doctype html><html><body><h1>Shop</h1><table>{rows}</table></body></html>"


@app.get("/products/{id}")
async def product(id: int):
    row = db.execute("SELECT * FROM products WHERE id = ?", (id,)).fetchone()
    if row is None:
        raise HTTPException(404)
    return dict(row)


@app.get("/cheap")
async def cheap(max: float):
    return [dict(row) for row in db.execute("SELECT * FROM products WHERE price < ? ORDER BY price LIMIT 20", (max,))]


@app.post("/orders")
async def order(wanted: Order):
    if wanted.count < 1:
        raise HTTPException(422, "how many?")
    with db:
        id = db.execute("INSERT INTO orders (product_id, count) VALUES (?, ?)", (wanted.product_id, wanted.count)).lastrowid
    return {"product_id": wanted.product_id, "count": wanted.count, "id": id}

const http = require("node:http")
const { DatabaseSync } = require("node:sqlite")

const db = new DatabaseSync("node.db")
db.exec("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, price REAL, stock INTEGER)")
db.exec("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER, count INTEGER)")
db.exec("CREATE INDEX IF NOT EXISTS products_price ON products (price)")
if (db.prepare("SELECT COUNT(*) AS n FROM products").get().n === 0) {
  db.exec("BEGIN")
  const add = db.prepare("INSERT INTO products (name, price, stock) VALUES (?, ?, ?)")
  for (let i = 1; i <= 10000; i++) add.run(`Product <${i}>`, ((i * 7919) % 10000) / 100, i % 50)
  db.exec("COMMIT")
}

const some = db.prepare("SELECT * FROM products WHERE id <= 50 ORDER BY id").all()
const byId = db.prepare("SELECT * FROM products WHERE id = ?")
const cheap = db.prepare("SELECT * FROM products WHERE price < ? ORDER BY price LIMIT 20")
const addOrder = db.prepare("INSERT INTO orders (product_id, count) VALUES (?, ?)")
const letters = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }
const escape = text => text.replace(/[&<>"']/g, c => letters[c])

function send(res, status, type, body) {
  res.writeHead(status, { "Content-Type": type, "Content-Length": Buffer.byteLength(body) })
  res.end(body)
}
const json = (res, value) => send(res, 200, "application/json", JSON.stringify(value))

http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost")
  const path = url.pathname
  if (req.method === "GET" && path === "/hello") return send(res, 200, "text/plain; charset=utf-8", "Hello")
  if (req.method === "GET" && path === "/list") return json(res, some)
  if (req.method === "GET" && path === "/page") {
    const rows = some.map(p => `<tr><td>${escape(p.name)}</td><td>${p.price.toFixed(2)}</td><td>${p.stock}</td></tr>`).join("")
    return send(res, 200, "text/html; charset=utf-8", `<!doctype html><html><body><h1>Shop</h1><table>${rows}</table></body></html>`)
  }
  if (req.method === "GET" && path === "/cheap") return json(res, cheap.all(Number(url.searchParams.get("max"))))
  if (req.method === "GET" && path.startsWith("/products/")) {
    const found = byId.get(Number(path.slice(10)))
    return found ? json(res, found) : send(res, 404, "text/plain", "not found")
  }
  if (req.method === "POST" && path === "/orders") {
    let body = ""
    req.on("data", part => (body += part))
    req.on("end", () => {
      const wanted = JSON.parse(body)
      if (!(wanted.count >= 1)) return send(res, 422, "text/plain", "how many?")
      const { lastInsertRowid } = addOrder.run(wanted.product_id, wanted.count)
      json(res, { product_id: wanted.product_id, count: wanted.count, id: Number(lastInsertRowid) })
    })
    return
  }
  send(res, 404, "text/plain", "not found")
}).listen(8000, "127.0.0.1")

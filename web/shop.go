package main

import (
	"database/sql"
	"encoding/json"
	"errors"
	"fmt"
	"html"
	"log"
	"net/http"
	"strconv"
	"strings"

	_ "github.com/mattn/go-sqlite3"
)

type Product struct {
	ID    int     `json:"id"`
	Name  string  `json:"name"`
	Price float64 `json:"price"`
	Stock int     `json:"stock"`
}

type Order struct {
	ID        int64 `json:"id"`
	ProductID int   `json:"product_id"`
	Count     int   `json:"count"`
}

func must[T any](value T, err error) T {
	if err != nil {
		log.Fatal(err)
	}
	return value
}

func read(rows *sql.Rows, err error) ([]Product, error) {
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	found := []Product{}
	for rows.Next() {
		var p Product
		if err := rows.Scan(&p.ID, &p.Name, &p.Price, &p.Stock); err != nil {
			return nil, err
		}
		found = append(found, p)
	}
	return found, rows.Err()
}

func send(w http.ResponseWriter, value any, err error) {
	if err != nil {
		http.Error(w, "problem", http.StatusInternalServerError)
		return
	}
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(value)
}

func main() {
	db := must(sql.Open("sqlite3", "go.db?_busy_timeout=5000"))
	must(db.Exec("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, price REAL, stock INTEGER)"))
	must(db.Exec("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER, count INTEGER)"))
	must(db.Exec("CREATE INDEX IF NOT EXISTS products_price ON products (price)"))
	var count int
	db.QueryRow("SELECT COUNT(*) FROM products").Scan(&count)
	if count == 0 {
		tx := must(db.Begin())
		for i := 1; i <= 10000; i++ {
			must(tx.Exec("INSERT INTO products (name, price, stock) VALUES (?, ?, ?)", fmt.Sprintf("Product <%d>", i), float64(i*7919%10000)/100, i%50))
		}
		if err := tx.Commit(); err != nil {
			log.Fatal(err)
		}
	}
	some := must(read(db.Query("SELECT * FROM products WHERE id <= 50 ORDER BY id")))
	byID := must(db.Prepare("SELECT * FROM products WHERE id = ?"))
	cheap := must(db.Prepare("SELECT * FROM products WHERE price < ? ORDER BY price LIMIT 20"))
	add := must(db.Prepare("INSERT INTO orders (product_id, count) VALUES (?, ?)"))

	http.HandleFunc("GET /hello", func(w http.ResponseWriter, r *http.Request) { fmt.Fprint(w, "Hello") })
	http.HandleFunc("GET /list", func(w http.ResponseWriter, r *http.Request) { send(w, some, nil) })
	http.HandleFunc("GET /page", func(w http.ResponseWriter, r *http.Request) {
		var out strings.Builder
		out.WriteString("<!doctype html><html><body><h1>Shop</h1><table>")
		for _, p := range some {
			fmt.Fprintf(&out, "<tr><td>%s</td><td>%.2f</td><td>%d</td></tr>", html.EscapeString(p.Name), p.Price, p.Stock)
		}
		out.WriteString("</table></body></html>")
		w.Header().Set("Content-Type", "text/html; charset=utf-8")
		fmt.Fprint(w, out.String())
	})
	http.HandleFunc("GET /products/{id}", func(w http.ResponseWriter, r *http.Request) {
		id, _ := strconv.Atoi(r.PathValue("id"))
		var p Product
		err := byID.QueryRow(id).Scan(&p.ID, &p.Name, &p.Price, &p.Stock)
		if errors.Is(err, sql.ErrNoRows) {
			http.NotFound(w, r)
			return
		}
		send(w, p, err)
	})
	http.HandleFunc("GET /cheap", func(w http.ResponseWriter, r *http.Request) {
		most, _ := strconv.ParseFloat(r.URL.Query().Get("max"), 64)
		found, err := read(cheap.Query(most))
		send(w, found, err)
	})
	http.HandleFunc("POST /orders", func(w http.ResponseWriter, r *http.Request) {
		var wanted Order
		if err := json.NewDecoder(r.Body).Decode(&wanted); err != nil || wanted.Count < 1 {
			http.Error(w, "how many?", http.StatusUnprocessableEntity)
			return
		}
		result, err := add.Exec(wanted.ProductID, wanted.Count)
		if err == nil {
			wanted.ID, err = result.LastInsertId()
		}
		send(w, wanted, err)
	})
	log.Fatal(http.ListenAndServe("127.0.0.1:8000", nil))
}

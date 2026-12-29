// A search tree whose nodes lie in one block: 300,000 numbers go in, then a million are looked up.
package main

import "fmt"

type Node struct {
	left, right *Node
	key, count  int32
}

var seed int64 = 5

func next() int32 {
	seed = seed * 16807 % 2147483647
	return int32(seed % 1000000)
}

var nodes = make([]Node, 0, 300001)
var root = made(500000)

func made(key int32) *Node {
	nodes = append(nodes, Node{key: key, count: 1})
	return &nodes[len(nodes)-1]
}

func insert(key int32) {
	node := root
	for node.key != key {
		next := &node.right
		if key < node.key {
			next = &node.left
		}
		if *next == nil {
			*next = made(key)
			return
		}
		node = *next
	}
	node.count++
}

func find(key int32) int32 {
	for node := root; node != nil; {
		if node.key == key {
			return node.count
		}
		if key < node.key {
			node = node.left
		} else {
			node = node.right
		}
	}
	return 0
}

func depth(node *Node) int {
	if node == nil {
		return 0
	}
	return 1 + max(depth(node.left), depth(node.right))
}

func main() {
	for i := 0; i < 300000; i++ {
		insert(next())
	}
	found := 0
	for i := 0; i < 1000000; i++ {
		found += int(find(next()))
	}
	fmt.Println("found", found, "depth", depth(root))
}

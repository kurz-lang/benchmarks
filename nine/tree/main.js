// A search tree: 300,000 numbers go in, then a million are looked up.
class Node {
  constructor(key) {
    this.key = key;
    this.count = 1;
    this.left = null;
    this.right = null;
  }
}

let seed = 5;
function next() {
  seed = (seed * 16807) % 2147483647;
  return seed % 1000000;
}

const root = new Node(500000);
function insert(key) {
  let node = root;
  while (node.key !== key) {
    const side = key < node.key ? "left" : "right";
    if (!node[side]) {
      node[side] = new Node(key);
      return;
    }
    node = node[side];
  }
  node.count++;
}

function find(key) {
  for (let node = root; node; node = key < node.key ? node.left : node.right) {
    if (node.key === key) return node.count;
  }
  return 0;
}

const depth = (node) => (node ? 1 + Math.max(depth(node.left), depth(node.right)) : 0);

for (let i = 0; i < 300000; i++) insert(next());
let found = 0;
for (let i = 0; i < 1000000; i++) found += find(next());
console.log("found", found, "depth", depth(root));

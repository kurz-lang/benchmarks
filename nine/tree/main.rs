// A search tree whose nodes lie in one list: 300,000 numbers go in, then a million are looked up.
const NONE: u32 = u32::MAX;

struct Node {
    key: i32,
    count: i32,
    left: u32,
    right: u32,
}

struct Tree(Vec<Node>);

impl Tree {
    fn made(&mut self, key: i32) -> u32 {
        self.0.push(Node { key, count: 1, left: NONE, right: NONE });
        self.0.len() as u32 - 1
    }

    fn insert(&mut self, key: i32) {
        let mut at = 0;
        loop {
            let node = &mut self.0[at];
            if node.key == key {
                node.count += 1;
                return;
            }
            let next = if key < node.key { node.left } else { node.right };
            if next == NONE {
                let new = self.made(key);
                let node = &mut self.0[at];
                if key < node.key {
                    node.left = new;
                } else {
                    node.right = new;
                }
                return;
            }
            at = next as usize;
        }
    }

    fn find(&self, key: i32) -> i32 {
        let mut at = 0;
        while at != NONE {
            let node = &self.0[at as usize];
            if node.key == key {
                return node.count;
            }
            at = if key < node.key { node.left } else { node.right };
        }
        0
    }

    fn depth(&self, at: u32) -> i32 {
        if at == NONE {
            return 0;
        }
        let node = &self.0[at as usize];
        1 + self.depth(node.left).max(self.depth(node.right))
    }
}

fn main() {
    let mut seed: i64 = 5;
    let mut next = || {
        seed = seed * 16807 % 2147483647;
        (seed % 1000000) as i32
    };
    let mut tree = Tree(Vec::with_capacity(300001));
    tree.made(500000);
    for _ in 0..300000 {
        tree.insert(next());
    }
    let mut found: i64 = 0;
    for _ in 0..1000000 {
        found += tree.find(next()) as i64;
    }
    println!("found {} depth {}", found, tree.depth(0));
}

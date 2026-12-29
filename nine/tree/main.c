// A search tree whose nodes lie in one block: 300,000 numbers go in, then a million are looked up.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    struct Node *left, *right;
    int32_t key, count;
} Node;

static int64_t seed = 5;
static int next(void) {
    seed = seed * 16807 % 2147483647;
    return (int)(seed % 1000000);
}

static Node *nodes, *root;
static int used;

static Node *made(int key) {
    Node *node = &nodes[used++];
    node->key = key;
    node->count = 1;
    return node;
}

static void insert(int key) {
    Node *node = root;
    while (node->key != key) {
        Node **next = key < node->key ? &node->left : &node->right;
        if (!*next) {
            *next = made(key);
            return;
        }
        node = *next;
    }
    node->count++;
}

static int find(int key) {
    for (Node *node = root; node; node = key < node->key ? node->left : node->right) {
        if (node->key == key) return node->count;
    }
    return 0;
}

static int depth(const Node *node) {
    if (!node) return 0;
    int left = depth(node->left), right = depth(node->right);
    return 1 + (left > right ? left : right);
}

int main(void) {
    nodes = calloc(300001, sizeof *nodes);
    root = made(500000);
    for (int i = 0; i < 300000; i++) insert(next());
    int64_t found = 0;
    for (int i = 0; i < 1000000; i++) found += find(next());
    printf("found %lld depth %d\n", (long long)found, depth(root));
    free(nodes);
}

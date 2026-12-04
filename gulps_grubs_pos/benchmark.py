import time
import math
import random
from data_structures import AVLTree

# Algorithm 1: Linear Search (Baseline - O(n))
def linear_search_by_code(products, target_code):
    target_norm = str(target_code).strip().casefold()
    for p in products:
        if str(p['code']).strip().casefold() == target_norm:
            return p
    return None

# Algorithm 2: Binary Search in AVL Tree (Selected - O(log n))
def binary_search_in_avl_tree(tree, target_code):
    return tree.search(target_code)

sizes = [100, 1_000, 10_000, 50_000]

print(f"\n{'Catalog Size':<14} | {'Linear Search (ms)':<20} | {'Binary Search in AVL Tree (ms)':<30} | {'Speedup':<10}")
print("-" * 83)

for n in sizes:
    dataset = [{'id': i, 'code': f"GLP-{1000 + i}", 'name': f"Product {i}"} for i in range(n)]
    random.shuffle(dataset)

    tree = AVLTree()
    for item in dataset:
        tree.insert(item['code'], item)

    targets = [f"GLP-{1000 + random.randint(0, n)}" for _ in range(1000)]

    t0 = time.perf_counter()
    for t in targets:
        linear_search_by_code(dataset, t)
    linear_ms = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    for t in targets:
        binary_search_in_avl_tree(tree, t)
    avl_ms = (time.perf_counter() - t0) * 1000

    speedup = linear_ms / avl_ms if avl_ms > 0 else 0
    print(f"{n:<14,} | {linear_ms:<20.4f} | {avl_ms:<30.4f} | {speedup:,.1f}x")
print()

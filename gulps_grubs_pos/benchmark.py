import time
import random
from data_structures import AVLTree

# Algorithm 1: Linear Search (Baseline)
def linear_search_by_code(products, target_code):
    target_norm = str(target_code).strip().casefold()
    for p in products:
        if str(p['code']).strip().casefold() == target_norm:
            return p
    return None

# Algorithm 2: AVL Tree Binary Search (Selected)
def avl_search_by_code(tree, target_code):
    return tree.search(target_code)

sizes = [100, 1_000, 10_000, 50_000]

print(f"\n{'Catalog Size':<15} | {'Linear Search (ms)':<20} | {'AVL Tree Search (ms)':<20} | {'Speedup':<10}")
print("-" * 74)

for n in sizes:
    # Build identical dataset
    dataset = [{'id': i, 'code': f"GLP-{1000 + i}", 'name': f"Product {i}"} for i in range(n)]
    random.shuffle(dataset)
    
    # Populate AVL Tree
    tree = AVLTree()
    for item in dataset:
        tree.insert(item['code'], item)
        
    # Generate 1,000 random lookup queries (including misses)
    targets = [f"GLP-{1000 + random.randint(0, n)}" for _ in range(1000)]
    
    # Measure Linear Search
    t0 = time.perf_counter()
    for t in targets:
        linear_search_by_code(dataset, t)
    linear_ms = (time.perf_counter() - t0) * 1000
    
    # Measure AVL Tree Search
    t0 = time.perf_counter()
    for t in targets:
        avl_search_by_code(tree, t)
    avl_ms = (time.perf_counter() - t0) * 1000
    
    speedup = linear_ms / avl_ms if avl_ms > 0 else 0
    print(f"{n:<15,} | {linear_ms:<20.4f} | {avl_ms:<20.4f} | {speedup:,.1f}x")
print()

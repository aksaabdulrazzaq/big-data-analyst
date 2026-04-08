import os

def map_task(node_path):
    word_count = 0
    for filename in os.listdir(node_path):
        if filename.startswith("block_"):
            with open(os.path.join(node_path, filename), 'r', errors='ignore') as f:
                content = f.read()
                word_count += len(content.split())
    return word_count

def run_mapreduce():
    nodes = ['/data/dn1', '/data/dn2', '/data/dn3']
    results = []
    
    # MAP PHASE
    print("Starting Map Phase...")
    for node in nodes:
        count = map_task(node)
        results.append(count)
        print(f"Node {node} mapped count: {count}")
    
    # REDUCE PHASE
    print("Starting Reduce Phase...")
    total_count = sum(results)
    print(f"Final Reduced Word Count: {total_count}")

if __name__ == "__main__":
    run_mapreduce()
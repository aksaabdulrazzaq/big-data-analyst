import os

def split_and_distribute(file_path, datanode_paths):
    block_size = 1024  # 1KB
    block_index = 0
    
    if not os.path.exists(file_path):
        print(f"File {file_path} not found.")
        return

    with open(file_path, 'rb') as f:
        while True:
            chunk = f.read(block_size)
            if not chunk:
                break
            
            # Round Robin selection
            target_node = datanode_paths[block_index % len(datanode_paths)]
            block_name = f"block_{block_index}.bin"
            
            # Create path if not exists
            if not os.path.exists(target_node):
                os.makedirs(target_node)

            with open(os.path.join(target_node, block_name), 'wb') as block_file:
                block_file.write(chunk)
            
            block_index += 1
    print(f"Distributed {block_index} blocks from {file_path}")

if __name__ == "__main__":
    # Yahan check karein ke file ka naam bilkul sahi ho
    datasets = ['StudentPerformanceFactors.csv'] 
    nodes = ['/data/dn1', '/data/dn2', '/data/dn3']
    
    # Clean old data
    for node in nodes:
        if os.path.exists(node):
            for f in os.listdir(node):
                if f.startswith("block_"):
                    os.remove(os.path.join(node, f))

    for ds in datasets:
        split_and_distribute(ds, nodes)
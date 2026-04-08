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
            
            with open(os.path.join(target_node, block_name), 'wb') as block_file:
                block_file.write(chunk)
            
            block_index += 1
    print(f"Distributed {block_index} blocks from {file_path}")

if __name__ == "__main__":
    # Simulate 4 datasets for processing
    datasets = ['data1.txt', 'data2.txt', 'data3.txt', 'data4.txt']
    nodes = ['/data/dn1', '/data/dn2', '/data/dn3']
    
    for ds in datasets:
        # Create dummy data if not exists
        if not os.path.exists(ds):
            with open(ds, 'w') as f: f.write("Hadoop simulation logic " * 100)
        split_and_distribute(ds, nodes)
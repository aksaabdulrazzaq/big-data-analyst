import os

# IP-based mapping as per assignment requirements
node_ips = {
    "172.20.0.3": "/data/dn1",
    "172.20.0.4": "/data/dn2",
    "172.20.0.5": "/data/dn3"
}

def split_and_distribute(file_path, datanode_paths):
    block_size = 1024  # 1KB per block
    block_index = 0
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found. Please upload the Kaggle dataset.")
        return

    with open(file_path, 'rb') as f:
        while True:
            chunk = f.read(block_size)
            if not chunk:
                break
            
            # Round Robin selection among IPs/Nodes
            target_node = datanode_paths[block_index % len(datanode_paths)]
            block_name = f"block_{block_index}.bin"
            
            # Ensure the target directory exists
            if not os.path.exists(target_node):
                os.makedirs(target_node)

            # Write the chunk to the specific node path
            with open(os.path.join(target_node, block_name), 'wb') as block_file:
                block_file.write(chunk)
            
            block_index += 1
            
    print(f"Distributed {block_index} blocks to nodes using IP mapping.")

if __name__ == "__main__":
    # Dataset name from Kaggle
    datasets = ['StudentPerformanceFactors.csv'] 
    
    # Extracting paths from our IP dictionary
    nodes = list(node_ips.values())
    
    print("Starting Ingestion with IP-based distribution...")
    
    # Cleanup old blocks before starting
    for node_path in nodes:
        if os.path.exists(node_path):
            for f in os.listdir(node_path):
                if f.startswith("block_"):
                    os.remove(os.path.join(node_path, f))

    # Process the dataset
    for ds in datasets:
        split_and_distribute(ds, nodes)
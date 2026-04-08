# data_gen.py
for i in range(1, 6):
    with open(f'dataset_{i}.txt', 'w') as f:
        f.write("Hadoop simulation data. " * 500) # Takreeban 12KB ki file
print("5 Datasets created successfully!")

import os
import time

path = os.path.join("My_Project", "assignments", "task1")

# 1. Create nested directories
os.makedirs(path, exist_ok=True)

# 2. Display directory information
print("Current Working Directory:", os.getcwd())
print("Byte String Format:", os.getcwdb())

# 3. Create and write a file
file_path = os.path.join(path, "sample.py")

with open(file_path, "w") as file:
    file.write("print('Python Assignment')")

# 4. Check directory
print(os.path.isdir(path))

# 5. Calculate total file size
total_size = 0

for root, dirs, files in os.walk("My_Project"):
    for filename in files:
        full_path = os.path.join(root, filename)
        total_size += os.path.getsize(full_path)

print("total_size:", total_size, "bytes")

# 6. Retrieve file timestamps
print("access time:", time.ctime(os.path.getatime(file_path)))
print("Last modified time:", time.ctime(os.path.getmtime(file_path)))

# 7. List directory contents
print("list of files in the directory:", os.listdir(path))

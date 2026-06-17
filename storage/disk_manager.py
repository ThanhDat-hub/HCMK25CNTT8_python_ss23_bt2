import math

def calculate_disk_blocks(size_bytes: int, block_size: int = 4096):
   
    return math.ceil(size_bytes / block_size)
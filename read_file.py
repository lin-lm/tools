import os
import math
import aiofiles
import click

def readable_size(size_bytes):
    if size_bytes == 0:
        return "0B"
    size_name = ("B", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB")
    i = int(math.floor(math.log(size_bytes, 1024)))
    p = math.pow(1024, i)
    s = round(size_bytes / p, 2)
    return f"{s} {size_name[i]}"

def list_files(directory):
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            file_size = os.path.getsize(file_path)
            readable_file_size = readable_size(file_size)
            # 输出文件的上级目录（即文件所在的文件夹）
            parent_directory = os.path.dirname(file_path)
            # 为了使输出更简洁，可以选择只输出相对于指定目录的路径部分
            relative_parent_directory = os.path.relpath(parent_directory, directory)
            print(f"{relative_parent_directory} | {file} | {readable_file_size}")

# 指定你要遍历的文件夹路径
directory_path = 'D:\\WorkSpace'
list_files(directory_path)


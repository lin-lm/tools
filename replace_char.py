import re
import os

# 读取本地文件并把 “1.” 这样的章标题替换为 “第1章、”

def read_and_replace(input_file, output_file):
    try:
        # 检查输入文件是否存在
        if not os.path.isfile(input_file):
            print(f"错误：输入文件 '{input_file}' 不存在。")
            return
        
        # 读取输入文件内容
        with open(input_file, 'r', encoding='utf-8') as file:
            text = file.read()
        
        # 使用正则表达式进行替换
        replaced_text = re.sub(r'(\d+)(\.)(?:\s*)', r'第\1章、', text)
        #replaced_text = re.sub(r'(\d+)(\.)(.*?)(?=\s*\d*\.|$)', r'第\1章、\3', text)
        
        # 写入输出文件
        with open(output_file, 'w', encoding='utf-8') as file:
            file.write(replaced_text)
        
        print(f"替换完成，结果已保存到 {output_file}")
        
    except PermissionError:
        print(f"错误：没有权限读取输入文件 '{input_file}' 或写入输出文件 '{output_file}'。")
    except Exception as e:
        print(f"发生了一个错误：{e}")

# 示例用法
input_filename = 'D:\\工作学习\\法考\\2025主观\\2025必看\\名词解释\\行政法名词.txt'  # 请替换为你的输入文件名
output_filename = 'D:\\工作学习\\法考\\2025主观\\2025必看\\名词解释\\行政法名词1.txt'  # 请替换为你的输出文件名

read_and_replace(input_filename, output_filename)

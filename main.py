import os
import re
from datetime import datetime


def expand_user_path(path):
    """扩展包含~的路径为完整路径"""
    return os.path.expanduser(path)


def extract_unchecked_items(markdown_text):
    """
    从markdown文本中提取未打勾的项目
    
    参数:
    markdown_text: markdown格式的文本
    
    返回:
    list: 包含所有未打勾项目的列表
    """
    unchecked_items = []
    
    # 按行分割文本
    lines = markdown_text.split('\n')
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # 检查是否是未打勾的项目行
        if line.startswith('- [ ]'):
            # 提取项目标题（去掉"- [ ]"部分）
            title = line[5:].strip()
            item_content = [title]
            
            # 收集该项目下的所有内容行，直到遇到下一个项目或空行
            i += 1
            while i < len(lines):
                next_line = lines[i].strip()
                # 如果遇到下一个项目、空行或者已经处理完所有行，则停止
                if (next_line.startswith('- [') or 
                    next_line == '' or 
                    i >= len(lines)):
                    break
                # 跳过已完成的标记行（包含✅的行）
                if '✅' not in next_line:
                    item_content.append(next_line)
                i += 1
            
            # 将该项目内容合并为一个字符串
            if item_content:
                unchecked_items.append('\n'.join(item_content))
        else:
            i += 1
    
    return unchecked_items


def add_checkboxes_to_file(input_file_path):
    """
    为文件中的每个项目添加勾选框
    
    参数:
    input_file_path: 输入文件的完整路径
    
    返回:
    str: 输出文件的路径
    """
    try:
        # 扩展用户路径
        input_file_path = expand_user_path(input_file_path)
        
        # 检查文件是否存在
        if not os.path.exists(input_file_path):
            print(f"错误：文件不存在 - {input_file_path}")
            return None
        
        # 读取文件内容
        with open(input_file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # 处理内容，为每个项目添加勾选框
        processed_content = add_checkboxes_to_text(content)
        
        # 生成输出文件名（在原文件名后加b）
        file_dir = os.path.dirname(input_file_path)
        file_name = os.path.basename(input_file_path)
        name_without_ext, ext = os.path.splitext(file_name)
        output_file_name = f"{name_without_ext}b{ext}"
        output_file_path = os.path.join(file_dir, output_file_name)
        
        # 写入输出文件
        with open(output_file_path, 'w', encoding='utf-8') as output_file:
            output_file.write(processed_content)
        
        print(f"成功添加勾选框到: {output_file_path}")
        return output_file_path
        
    except Exception as e:
        print(f"处理文件时出错: {e}")
        return None


def add_checkboxes_to_text(text):
    """
    为文本中的每个项目添加勾选框
    
    参数:
    text: 原始文本
    
    返回:
    str: 处理后的文本
    """
    # 按空行分割项目
    projects = re.split(r'\n\s*\n', text.strip())
    processed_projects = []
    
    for project in projects:
        lines = project.split('\n')
        if not lines:
            continue
            
        # 为项目的每一行添加适当的前缀
        processed_lines = []
        for i, line in enumerate(lines):
            line = line.strip()
            if not line:
                continue
                
            # 第一行添加勾选框
            if i == 0:
                processed_lines.append(f"- [ ] {line}")
            # 其他行添加两个空格缩进
            else:
                processed_lines.append(f"  {line}")
        
        # 将处理后的项目添加到结果中
        if processed_lines:
            processed_projects.append('\n'.join(processed_lines))
    
    # 用两个空行连接项目，确保项目之间有明显的分隔
    return '\n\n'.join(processed_projects)


def parse_date_from_filename(filename):
    """
    从文件名中解析日期，支持xxxx-xx-xx格式
    
    参数:
    filename: 文件名
    
    返回:
    datetime对象或None（如果无法解析）
    """
    # 尝试匹配xxxx-xx-xx格式的日期
    date_pattern = r'(\d{4}-\d{2}-\d{2})'
    match = re.search(date_pattern, filename)
    
    if match:
        try:
            return datetime.strptime(match.group(1), '%Y-%m-%d')
        except ValueError:
            return None
    return None


def get_sorted_md_files(directory):
    """
    获取目录中的markdown文件，并按日期倒序排序
    
    参数:
    directory: 目录路径
    
    返回:
    list: 按日期倒序排序的文件列表
    """
    if not os.path.exists(directory):
        return []
    
    md_files = [f for f in os.listdir(directory) if f.endswith('.md')]
    
    # 为每个文件解析日期并排序
    files_with_dates = []
    for file in md_files:
        date = parse_date_from_filename(file)
        files_with_dates.append((file, date))
    
    # 按日期倒序排序（有日期的在前，无日期的在后）
    files_with_dates.sort(key=lambda x: x[1] if x[1] else datetime.min, reverse=True)
    
    return [file for file, _ in files_with_dates]


def process_invoice_file(input_file_path):
    """
    处理发票markdown文件，提取未打勾项目
    
    参数:
    input_file_path: 输入文件的完整路径
    
    返回:
    str: 输出文件的路径
    """
    try:
        # 扩展用户路径
        input_file_path = expand_user_path(input_file_path)
        
        # 检查文件是否存在
        if not os.path.exists(input_file_path):
            print(f"错误：文件不存在 - {input_file_path}")
            return None
        
        # 读取文件内容
        with open(input_file_path, 'r', encoding='utf-8') as file:
            markdown_text = file.read()
        
        # 提取未打勾的项目
        unchecked_items = extract_unchecked_items(markdown_text)
        
        # 生成输出文件名（在原文件名后加a）
        file_dir = os.path.dirname(input_file_path)
        file_name = os.path.basename(input_file_path)
        name_without_ext, ext = os.path.splitext(file_name)
        output_file_name = f"{name_without_ext}a{ext}"
        output_file_path = os.path.join(file_dir, output_file_name)
        
        # 写入输出文件，使用指定的格式
        with open(output_file_path, 'w', encoding='utf-8') as output_file:
            if unchecked_items:
                output_file.write("# 未完成发票项目\n")
                output_file.write("=" * 50 + "\n")
                for i, item in enumerate(unchecked_items, 1):
                    output_file.write(f"{i}. {item}\n")
                    output_file.write("-" * 30 + "\n")
                print(f"成功导出 {len(unchecked_items)} 个未完成项目到: {output_file_path}")
            else:
                output_file.write("# 所有发票项目已完成\n")
                output_file.write("=" * 50 + "\n")
                print("所有发票项目已完成！")
        
        return output_file_path
        
    except FileNotFoundError:
        print(f"错误：文件未找到 - {input_file_path}")
        return None
    except Exception as e:
        print(f"处理文件时出错: {e}")
        return None


def main():
    """
    主函数 - 处理指定路径的markdown文件
    """
    # 基础路径
    base_path = "E:\obsidian\dreambot\998-Temp\发票"
    
    # 获取目录下所有markdown文件并按日期倒序排序
    expanded_base_path = expand_user_path(base_path)
    
    if not os.path.exists(expanded_base_path):
        print(f"目录不存在: {expanded_base_path}")
        return
    
    md_files = get_sorted_md_files(expanded_base_path)
    
    if not md_files:
        print(f"在 {expanded_base_path} 目录下未找到markdown文件")
        return
    
    print("找到以下markdown文件（按日期倒序排列）:")
    for i, file in enumerate(md_files, 1):
        date = parse_date_from_filename(file)
        date_str = date.strftime('%Y-%m-%d') if date else "未知日期"
        print(f"{i}. {file} ({date_str})")
    
    # 让用户选择文件
    try:
        choice = int(input("\n请选择要处理的文件编号: ")) - 1
        if 0 <= choice < len(md_files):
            selected_file = md_files[choice]
            input_file_path = os.path.join(base_path, selected_file)
            
            # 让用户选择操作
            print(f"\n已选择文件: {selected_file}")
            print("请选择操作:")
            print("1. 提取未完成项目")
            print("2. 为项目添加勾选框")
            
            operation_choice = input("\n请输入操作编号 (1 或 2): ").strip()
            
            if operation_choice == "1":
                print("\n正在提取未完成项目...")
                output_path = process_invoice_file(input_file_path)
                if output_path:
                    print(f"处理完成！输出文件: {output_path}")
            elif operation_choice == "2":
                print("\n正在为项目添加勾选框...")
                output_path = add_checkboxes_to_file(input_file_path)
                if output_path:
                    print(f"处理完成！输出文件: {output_path}")
            else:
                print("无效的操作选择")
        else:
            print("无效的选择")
    except ValueError:
        print("请输入有效的数字")


# 如果你知道具体的文件名，也可以直接调用这些函数
def process_specific_file(file_name, operation="extract"):
    """
    直接处理指定文件名的函数
    
    参数:
    file_name: 文件名
    operation: 操作类型，'extract' 或 'add_checkboxes'
    """
    base_path = "E:/obsidian//dreambot/998-Temp/发票"
    input_file_path = os.path.join(base_path, file_name)
    
    if operation == "extract":
        return process_invoice_file(input_file_path)
    elif operation == "add_checkboxes":
        return add_checkboxes_to_file(input_file_path)
    else:
        print("未知的操作类型")
        return None


# 测试添加勾选框功能
def test_add_checkboxes():
    """测试添加勾选框功能"""
    test_text = """梦蒂莎送卓越
黄米颗粒做26米

菲雨公主送创鑫
0.7咖啡植绒2件
黄米颗粒羊绒200米

百创
4米加厚佳积布黑色 387米

亿足
红棕豹纹米兰貂2件

乔佳送合发
卡其牛奶丝35米

菲雨公主0.7咖啡植绒124+100米

耐力中底
1645咖啡水晶超柔  260米127+125=252
0090卡其水晶超柔  60米

新利皮革（步云路58号）
0.7黑色植绒1件（100米）100

可以美吖送2栋
L102射出钩黄色2个
L102不抓毛黄色3个，A173不抓毛棕色2个

富邦复合厂
本白8米双面布10件，黑色8米双面布1件

迎新复合厂
黑色薄羊毛3件，白色薄羊毛1件"""
    
    result = add_checkboxes_to_text(test_text)
    print("测试结果:")
    print(result)

if __name__ == "__main__":
    # 如果要测试添加勾选框功能，取消下面的注释
    # test_add_checkboxes()
    # exit()
    
    main()
from pathlib import Path


def count_word(content):
    """统计单词和查找特定单词"""
    # 分割单词
    words = content.split()
    total_words = len(words)
    print(f"文件总单词数: {total_words}")

    # 获取用户要查找的单词
    need_word = input("请输入要查找的单词: ")

    # 统计单词出现次数（不区分大小写）
    # 需要将整个文本转换为小写，然后统计
    content_lower = content.lower()
    need_word_lower = need_word.lower()

    # 使用split后统计会更准确（避免部分匹配）
    word_count = 0
    for word in words:
        if word.lower() == need_word_lower:
            word_count += 1

    print(f"单词 '{need_word}' 出现的次数: {word_count}")

    # 可选：显示单词出现的上下文
    if word_count > 0:
        print("\n单词出现的位置（前5处）：")
        lines = content.split('\n')
        found = 0
        for i, line in enumerate(lines, 1):
            if need_word_lower in line.lower():
                # 高亮显示找到的单词
                highlighted_line = line.lower().replace(need_word_lower, f"**{need_word}**")
                print(f"行 {i}: {highlighted_line}")
                found += 1
                if found >= 5:  # 只显示前5处
                    break


def main():
    """主函数"""
    # 获取文件路径
    path_input = input("请输入文件路径: ").strip()

    # 处理Windows路径中的转义字符
    # 移除可能的引号
    if path_input.startswith('"') and path_input.endswith('"'):
        path_input = path_input[1:-1]
    elif path_input.startswith("'") and path_input.endswith("'"):
        path_input = path_input[1:-1]

    path = Path(path_input)

    # 尝试多种编码读取文件
    encodings_to_try = ['utf-8', 'gbk', 'gb2312', 'big5', 'utf-16']

    content = None
    used_encoding = None

    for encoding in encodings_to_try:
        try:
            content = path.read_text(encoding=encoding)
            used_encoding = encoding
            print(f"✓ 文件读取成功，使用编码: {encoding}")
            break
        except UnicodeDecodeError:
            continue
        except FileNotFoundError:
            print(f"✗ 文件不存在: {path}")
            return
        except PermissionError:
            print(f"✗ 没有权限读取文件: {path}")
            return
        except OSError as e:
            print(f"✗ 读取文件时出错: {e}")
            return

    if content is None:
        print("✗ 无法解码文件，请检查文件编码")
        return

    # 调用单词统计函数
    count_word(content)


# 运行主函数
if __name__ == "__main__":
    main()
# from pathlib import Path
#
# def count_word():
#     word = content.split()
#     new_word = len(word)
#     print(f"总单词数: {new_word}")
#
# # 1. 获取用户输入的字符串
# user_input = input("please enter your file place: ").strip()

# 2. 处理字符串（移除引号）
# if user_input.startswith('"') and user_input.endswith('"'):
#     user_input = user_input[1:-1]
# elif user_input.startswith("'") and user_input.endswith("'"):
#     user_input = user_input[1:-1]
#
# # 3. 创建Path对象
# path_input = Path(user_input)
#
# try:
#     content = path_input.read_text(encoding='gbk')
# except FileNotFoundError:
#     print('Sorry not find file')
# except UnicodeDecodeError:
#     print('编码错误，尝试其他编码...')
#     try:
#         content = path_input.read_text(encoding='utf-8')
#     except Exception as e:
#         print(f'读取失败: {e}')
#         exit()
# else:
#     count_word()
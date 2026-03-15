#穷举法（求逆元）
# def mod_inverse_brute_force(a=9,m=26):#定义函数
#     for i in range (1,m):#共循环m-1次
#         if(a*i)%m==1:
#             print(f"{a}在mod{m}下的逆元为：{i}")
#             return i
#     print(f"{a}在模{m}下无逆元")
#     return None
# result = mod_inverse_brute_force(9,26)#调用

#欧几里得算法
import numpy as np


def mod_inverse(a, m):
    """求模m下的逆元"""
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return None


def hill_decrypt_with_padding(ciphertext, key_matrix):
    """
    希尔密码解密函数，考虑填充
    ciphertext: 密文字符串
    key_matrix: 密钥矩阵
    """
    # 字母到数字的映射 (a=0, b=1, ..., z=25)
    char_to_num = {chr(i + 97): i for i in range(26)}
    num_to_char = {i: chr(i + 97) for i in range(26)}

    # 将密文转换为数字列表
    cipher_nums = [char_to_num[c] for c in ciphertext.lower()]

    print(f"密文数字表示: {cipher_nums}")

    # 将密钥矩阵转换为numpy数组
    K = np.array(key_matrix)

    # 计算密钥矩阵的行列式
    det = int(np.round(np.linalg.det(K)))

    # 求行列式的模26逆元
    det_inv = mod_inverse(det % 26, 26)
    if det_inv is None:
        raise ValueError("密钥矩阵在模26下不可逆")

    # 计算伴随矩阵
    # 对于2x2矩阵 [[a,b],[c,d]]，伴随矩阵是 [[d,-b],[-c,a]]
    adjoint = np.array([[K[1, 1], -K[0, 1]],
                        [-K[1, 0], K[0, 0]]])

    # 计算逆矩阵: K_inv = det_inv * adjoint mod 26
    K_inv = (det_inv * adjoint) % 26

    # 确保所有元素都是非负的
    K_inv = K_inv % 26

    print(f"密钥矩阵 K = \n{K}")
    print(f"行列式 det(K) = {det}")
    print(f"行列式的逆元 = {det_inv}")
    print(f"伴随矩阵 = \n{adjoint}")
    print(f"逆矩阵 K_inv = \n{K_inv}")

    # 解密过程
    plaintext_nums = []

    for i in range(0, len(cipher_nums), 2):
        # 获取当前分组的密文向量
        cipher_vector = np.array([cipher_nums[i], cipher_nums[i + 1]])

        # 解密: P = (K_inv * C) mod 26
        # 先计算矩阵乘法，然后对每个元素取模26
        plain_vector_unmod = np.dot(K_inv, cipher_vector)
        plain_vector = plain_vector_unmod % 26

        # 确保结果在0-25范围内
        plain_vector = [int(x) for x in plain_vector]

        plaintext_nums.extend(plain_vector)

        print(f"\n分组 {i // 2 + 1}:")
        print(f"  密文向量: {cipher_vector} -> {ciphertext[i]}{ciphertext[i + 1]}")
        print(f"  矩阵乘法: {K_inv} × {cipher_vector} = {plain_vector_unmod}")
        print(f"  取模26: {plain_vector_unmod} mod 26 = {plain_vector}")
        print(f"  明文: {num_to_char[plain_vector[0]]}{num_to_char[plain_vector[1]]}")

    # 将数字转换回字母
    plaintext = ''.join(num_to_char[num] for num in plaintext_nums)

    return plaintext


# 主程序
def main():
    # 密文和密钥矩阵
    ciphertext = "iezrxjzvldsm"
    key_matrix = [[3, 3], [2, 5]]

    print("希尔密码解密过程")
    print("=" * 50)
    print(f"密文: {ciphertext}")
    print(f"密钥矩阵: {key_matrix}")
    print()

    try:
        # 解密
        plaintext = hill_decrypt_with_padding(ciphertext, key_matrix)

        print("\n" + "=" * 50)
        print(f"解密结果 (含填充): {plaintext}")

        # 检查是否需要去除填充
        # 如果最后一个字符是'a'，可能是填充字符
        if plaintext[-1] == 'a':
            plaintext_no_padding = plaintext[:-1]
            print(f"去除填充后: {plaintext_no_padding}")

    except Exception as e:
        print(f"解密过程中出现错误: {e}")


if __name__ == "__main__":
    main()
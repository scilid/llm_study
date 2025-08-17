"""
L3.py 极简使用例子
"""
from dotenv import load_dotenv
load_dotenv(override=True)

from l3 import call_functioncalling_llm


def add_numbers(a: int, b: int) -> int:
    """
    两个数字相加
    
    Args:
        a: 第一个数字
        b: 第二个数字
    
    Returns:
        两数之和
    """
    return a + b


def main():
    print("🚀 L3.py 极简例子")
    print("=" * 40)
    
    # 用户需求
    user_query = "计算 5 加 3 的结果"
    print(f"用户输入: {user_query}")
    
    # 使用 l3 生成函数调用代码
    generated_code = call_functioncalling_llm(user_query, add_numbers)
    print(f"生成代码: {generated_code}")
    
    # 执行生成的代码
    try:
        result = eval(generated_code)
        print(f"执行结果: {result}")
    except Exception as e:
        print(f"执行失败: {e}")


if __name__ == "__main__":
    main()

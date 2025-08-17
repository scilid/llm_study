"""
🚀 L3.py 极简使用例子
用途: 演示如何使用改造后的 l3.py 进行智能函数调用
"""
from dotenv import load_dotenv
load_dotenv(override=True)

from l3 import call_functioncalling_llm


def add_numbers(a: int, b: int) -> int:
    """两个数字相加"""
    return a + b


if __name__ == "__main__":
    print("🚀 L3.py 极简例子")
    print("=" * 30)
    
    # 用户需求
    user_query = "计算 5 加 3 的结果"
    print(f"📝 用户输入: {user_query}")
    
    try:
        # 使用 l3 生成函数调用代码
        print("🔄 正在生成代码...")
        generated_code = call_functioncalling_llm(user_query, add_numbers)
        print(f"✨ 生成代码: {generated_code}")
        
        # 执行生成的代码
        print("⚡ 正在执行代码...")
        result = eval(generated_code)
        print(f"🎯 执行结果: {result}")
        
    except Exception as e:
        print(f"❌ 执行失败: {e}")
    
    print("=" * 30)
    print("✅ 例子执行完成")

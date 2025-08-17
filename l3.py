import os
import inspect
from typing import Optional
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

# 加载 .env 文件，覆盖现有环境变量
load_dotenv(override=True)


def get_env(name: str, default: Optional[str] = None) -> Optional[str]:
    """只获取环境变量，适合 Docker 环境。"""
    return os.environ.get(name, default)


def get_qwen_client():
    """获取配置好的通义千问客户端"""
    base_url = get_env(
        "DASHSCOPE_BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1"
    )
    api_key = get_env("DASHSCOPE_API_KEY")
    
    if not api_key:
        raise ValueError(
            "未检测到 API Key。请先设置环境变量 DASHSCOPE_API_KEY=你的DashScope密钥 再运行。\n"
            "示例(当前会话生效，PowerShell)：$env:DASHSCOPE_API_KEY=\"sk-xxxxx\""
        )
    
    model = get_env("QWEN_MODEL", "qwen-max")
    
    return ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=base_url,
        temperature=0.1,  # 函数调用需要较低的温度以确保稳定性
    )


def raven_post(prompt):
    """
    发送请求到通义千问端点 (保持原函数名兼容性)
    """
    chat = get_qwen_client()
    
    system_message = SystemMessage(content="""你是一个专业的Python代码生成助手。
根据用户的自然语言描述和提供的函数信息，生成准确的Python函数调用代码。
只返回可执行的Python代码，不要包含任何解释文字。""")
    
    human_message = HumanMessage(content=prompt)
    response = chat.invoke([system_message, human_message])
    
    # 模拟原始返回格式
    return [{"generated_text": response.content}]

def call_functioncalling_llm(prompt, api_to_call):
    """
    This function sends a request to get function call suggestions.
    Uses Qwen-Max instead of Raven for better Chinese support.
    """
    signature = inspect.signature(api_to_call)
    docstring = api_to_call.__doc__
    
    function_prompt = f'''Function:
{api_to_call.__name__}{signature}
"""{clean_docstring(docstring)}"""

User Query: {prompt}

请根据用户需求生成对应的函数调用代码，只返回函数调用代码：'''
    
    output = raven_post(function_prompt)
    call = output[0]["generated_text"].replace("Call:", "").strip()
    return call

def query_raven(prompt):
	"""
	This function sends a request to get function call suggestions.
	Uses Qwen-Max for better performance and Chinese support.
	"""
	enhanced_prompt = f"""
请根据以下描述生成Python函数调用代码：

{prompt}

只返回可执行的Python代码，不要包含解释："""
	
	output = raven_post(enhanced_prompt)
	call = output[0]["generated_text"].replace("Call:", "").strip()
	return call

def clean_docstring(docstring):
    if docstring is not None:
        # Remove leading and trailing whitespace
        docstring = docstring.strip()
    return docstring

def build_raven_prompt(function_list, user_query):
    import inspect
    raven_prompt = "可用的函数列表:\n\n"
    
    for i, function in enumerate(function_list, 1):
        signature = inspect.signature(function)
        docstring = function.__doc__
        prompt = f'''函数 {i}:
def {function.__name__}{signature}
    """
    {clean_docstring(docstring)}
    """

'''
        raven_prompt += prompt
        
    raven_prompt += f"\n用户需求: {user_query}\n\n请根据用户需求选择合适的函数并生成调用代码，只返回Python代码："
    
    output = raven_post(raven_prompt)
    return output[0]["generated_text"].replace("Call:", "").strip()

"""
L3.py 函数调用顺序图和文档
"""

def generate_sequence_diagram():
    """生成 L3.py 的函数调用顺序图"""
    
    mermaid_diagram = """
# L3.py 函数调用顺序图

```mermaid
sequenceDiagram
    participant User as 用户
    participant Main as 主程序
    participant L3 as l3.py
    participant Env as 环境配置
    participant QwenClient as 通义千问客户端
    participant LangChain as LangChain
    participant API as 通义千问API

    Note over User, API: L3.py 智能函数调用流程

    User->>Main: 提供自然语言需求
    Note right of User: "计算 5 加 3 的结果"

    Main->>L3: call_functioncalling_llm(prompt, function)
    Note right of Main: 传入用户需求和目标函数

    L3->>L3: clean_docstring()
    Note right of L3: 清理函数文档字符串

    L3->>L3: inspect.signature()
    Note right of L3: 获取函数签名信息

    L3->>L3: 构建结构化提示词
    Note right of L3: 组合函数信息和用户需求

    L3->>L3: raven_post(prompt)
    Note right of L3: 调用改造后的通信函数

    L3->>Env: load_dotenv(override=True)
    Note right of Env: 加载.env配置文件

    L3->>L3: get_qwen_client()
    Note right of L3: 获取配置好的客户端

    L3->>Env: get_env("DASHSCOPE_API_KEY")
    Env-->>L3: 返回API密钥

    L3->>Env: get_env("DASHSCOPE_BASE_URL")
    Env-->>L3: 返回API地址

    L3->>QwenClient: ChatOpenAI(model, api_key, base_url)
    Note right of QwenClient: 创建通义千问客户端

    L3->>LangChain: SystemMessage + HumanMessage
    Note right of LangChain: 构建消息对象

    LangChain->>API: HTTP POST 请求
    Note right of API: 发送到通义千问API

    API-->>LangChain: 返回生成的代码
    Note left of API: "add_numbers(5, 3)"

    LangChain-->>L3: response.content
    L3-->>L3: 格式化返回结果
    L3-->>Main: 返回生成的函数调用代码

    Main->>Main: eval(generated_code)
    Note right of Main: 执行生成的代码

    Main->>User: 显示结果
    Note left of User: "结果: 8"
```

## 核心函数调用链

### 1. 主要调用路径
```
用户输入 → call_functioncalling_llm() → raven_post() → get_qwen_client() → ChatOpenAI.invoke() → 返回结果
```

### 2. 关键函数说明

#### `call_functioncalling_llm(prompt, api_to_call)`
- **作用**: 主入口函数，处理单函数调用
- **流程**: 
  1. 提取函数签名和文档
  2. 构建结构化提示词
  3. 调用 `raven_post()` 发送请求
  4. 返回格式化的函数调用代码

#### `raven_post(prompt)`
- **作用**: 与通义千问API通信 (保持原函数名兼容性)
- **流程**:
  1. 调用 `get_qwen_client()` 获取客户端
  2. 构建系统消息和用户消息
  3. 通过LangChain发送请求
  4. 返回API响应

#### `get_qwen_client()`
- **作用**: 创建配置好的通义千问客户端
- **流程**:
  1. 从环境变量获取配置
  2. 验证API密钥
  3. 创建ChatOpenAI实例
  4. 返回客户端对象

#### `clean_docstring(docstring)`
- **作用**: 清理函数文档字符串格式
- **流程**: 移除前后空白字符

### 3. 数据流转
```
自然语言 → 结构化提示词 → API请求 → 生成代码 → 可执行函数调用
```

### 4. 错误处理层级
1. **环境配置错误**: `get_qwen_client()` 中检查API密钥
2. **API通信错误**: `raven_post()` 中捕获网络异常  
3. **代码生成错误**: 主程序中验证生成结果

## 极简使用流程

```python
# 1. 导入模块
from l3 import call_functioncalling_llm

# 2. 定义目标函数
def add_numbers(a: int, b: int) -> int:
    return a + b

# 3. 调用智能生成
code = call_functioncalling_llm("计算 5 加 3", add_numbers)

# 4. 执行生成的代码
result = eval(code)  # 输出: 8
```
"""
    
    return mermaid_diagram

if __name__ == "__main__":
    diagram = generate_sequence_diagram()
    print(diagram)

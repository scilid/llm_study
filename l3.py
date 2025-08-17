import inspect
import requests
import os

def qwen_max_post(payload):
    """
    Sends a payload to Qwen-Max API endpoint.
    """
    API_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
    api_key = os.getenv("DASHSCOPE_API_KEY", "your-api-key-here")
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

def call_functioncalling_llm(prompt, api_to_call):
    """
    This function sends a request to Qwen-Max to get function calling response.
    This will not generate justification and reasoning for the call, to save on latency.
    """
    signature = inspect.signature(api_to_call)
    docstring = api_to_call.__doc__
    prompt = f'''You are a helpful assistant that can call functions. Please analyze the user query and determine which function to call.

Available Function:
{api_to_call.__name__}{signature}
"""{clean_docstring(docstring)}"""

User Query: {prompt}

Please respond with the function call in the format: {api_to_call.__name__}(parameters)'''
    
    output = qwen_max_post({
        "model": "qwen-max",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.001,
        "max_tokens": 2048
    })
    response_text = output.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
    return response_text

def query_qwen(prompt):
    """
    This function sends a request to the TGI endpoint to get qwen's function call.
    This will not generate qwen's justification and reasoning for the call, to save on latency.
    """
    output = qwen_max_post({
        "model": "qwen-max",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.001,
        "max_tokens": 2048
    })
    response_text = output.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
    return response_text


def query_qwen_max(prompt):
    """
    This function sends a request to Qwen-Max API for general text generation.
    """
    output = qwen_max_post({
        "model": "qwen-max",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.001,
        "max_tokens": 2048
    })
    response_text = output.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
    return response_text

def clean_docstring(docstring):
    if docstring is not None:
        # Remove leading and trailing whitespace
        docstring = docstring.strip()
    return docstring

def build_qwen_prompt(function_list, user_query):
    import inspect
    qwen_prompt = "You are a helpful assistant that can call functions. Please analyze the user query and determine which function to call. Please provide separate function calls for each object. Multiple function calls must be separated by ';'.\n\nAvailable Functions:\n"
    
    for function in function_list:
        signature = inspect.signature(function)
        docstring = function.__doc__
        prompt = f'''
Function: {function.__name__}{signature}
"""{clean_docstring(docstring)}"""

'''
        qwen_prompt += prompt
        
    qwen_prompt += f"User Query: {user_query}\n\nPlease provide the appropriate function call with parameters."
    return qwen_prompt

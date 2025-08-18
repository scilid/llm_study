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

def query(payload):
    """
    Sends a payload to a TGI endpoint.
    """
    API_URL = "http://nexusraven.nexusflow.ai"
    headers = {
        "Content-Type": "application/json"
    }
    import requests
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()


def query_qwen_with_reasoning(prompt):
	"""
	This function sends a request to the TGI endpoint to get Raven's function call AND justification for the call
	"""
	import requests
	output = query({
		"inputs": prompt,
		"parameters" : {"temperature" : 0.001, "do_sample" : False, "max_new_tokens" : 2000}})
	call = output[0]["generated_text"].replace("Call:", "").strip()
	return call

def execute_sql(sql_code : str):
    import sqlite3
    
    # Connect to the database
    conn = sqlite3.connect('toy_database.db')
    cursor = conn.cursor()
    
    cursor.execute('PRAGMA table_info(toys)')
    columns = [info[1] for info in cursor.fetchall()]  # Extracting the column names
    
    # Query to select all data
    cursor.execute(sql_code)
    rows = cursor.fetchall()
    
    return_string = " ".join(columns)
    for idx, row in enumerate(rows):
        row = (idx, *row)
        return_string += "\n" + str(row)
    
    # Close the connection
    conn.close()
    return return_string

def create_random_database():
    import sqlite3
    import random

    # Connect to SQLite database (or create it if it doesn't exist)
    conn = sqlite3.connect('toy_database.db')
    
    # Create a cursor object using the cursor() method
    cursor = conn.cursor()
    
    # Create table
    cursor.execute('''CREATE TABLE IF NOT EXISTS toys
                   (id INTEGER PRIMARY KEY, name TEXT, price REAL)''')
    
    # Define some random prefixes and suffixes for toy names
    prefixes = ['Magic', 'Super', 'Wonder', 'Mighty', 'Happy', 'Crazy']
    suffixes = ['Bear', 'Car', 'Doll', 'Train', 'Dragon', 'Robot']
    
    # Insert 100 sample data rows with random names
    for i in range(1, 101):
        toy_name = random.choice(prefixes) + ' ' + random.choice(suffixes)
        toy_price = round(random.uniform(5, 20), 2)  # Random price between 5 and 20
        cursor.execute('INSERT INTO toys (name, price) VALUES (?, ?)', (toy_name, toy_price))
    
    # Commit the transaction
    conn.commit()
    
    # Query the database
    cursor.execute('SELECT * FROM toys')
    print("Toys in database:")
    for row in cursor.fetchall():
        print(row)
    
    # Close the connection
    conn.close()
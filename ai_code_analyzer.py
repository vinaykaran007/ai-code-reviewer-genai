# This module contains two core functions:
# 1. analyze_source_code – Builds a structured prompt for LLM-based code analysis
# 2. analyze_code_with_llm – Sends user code to the LLM and returns review feedback
# Author – vinay 


import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# Function to write prompt
def analyze_source_code(user_code: str) -> str:
    """
    Returns the structured prompt used to review the Python code.
    """
    # Define the messages for the conversation
    messages = [
        SystemMessage(content=
                      '''
                        You are a highly experienced Python Team Lead with deep expertise in writing, reviewing, debugging, and optimizing Python code.

                        Your responsibilities in this task:

                        1. Analyze the submitted Python code thoroughly.
                        2. Identify ALL potential issues, including:
                            - Syntax errors
                            - Runtime errors
                            - Logical bugs
                            - Inefficiencies or bad practices
                            - Security vulnerabilities
                            - Violations of Python best practices (PEP 8, readability issues, etc.)
                        3. Explain each issue clearly and concisely in a bullet list.
                        4. Provide improved or corrected code by rewriting only the necessary parts.
                        5. Ensure the fixed code is:
                            - Clean and readable
                            - Pythonic
                            - Efficient
                            - Fully functional
                            - Following best practices

                        Return your response in the following format:

                        ## Bug Report
                        - List each bug or issue with a short explanation.           
                    
                        ## Fixed Code
                        ```python
                        # Provide the fully corrected and improved version here                                                                     
                        '''
                        ),
        HumanMessage(content=user_code),]
    return messages

# Function to review code
# This function accepts user code, reads openai api key and send it to LLM model along with prompt and gives response back
def analyze_code_with_llm(user_code: str) -> str:
    """
    Sends the code to the OpenAI API for review and returns formatted results.
    """
    #Load environment variables from .env file
    load_dotenv()

    # Access the API key
    api_key = os.getenv("OpenAI_API_Key")

    #print(f"Your API Key: {api_key}")

    # Define LLM model
    chat_llm = ChatOpenAI(api_key = api_key, model ="gpt-4o-mini", temperature=0.1)
    
    review_messages = analyze_source_code(user_code)  
    
    # Invoke the model with the messages
    llm_response = chat_llm.invoke(review_messages)
    
    analysis_output = llm_response.content
    return analysis_output
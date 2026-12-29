# Please add your credentials in .env file
OpenAI_API_Key = ""

For installing streamlit - 
# Create a new environment
conda create -n streamlit_env python=3.11
 
# Activate it
conda activate streamlit_env
 
# Install prebuilt pyarrow and streamlit
conda install -c conda-forge pyarrow streamlit

#Install other packages
pip install python-dotenv
#pip install openai
pip install langchain-openai
pip install langchain_core
pip install langchain
pip install langchain-community


# Code execution –
streamlit run app.py

# Sample Python code to test -
a = 33
b = 200
if b > a:
print("b is greater than a")

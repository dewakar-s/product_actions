from langchain_openai import AzureChatOpenAI
import os 
from dotenv import load_dotenv
from product_fetching_implementations import product_fetch_tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# ⭐️ NEW IMPORT: Use the modern, single function for agent creation
from langchain.agents import create_agent 


load_dotenv()

AZURE_API_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_ENDPOINT = os.getenv("ENDPOINT_URL")
DEPLOYMENT_NAME = os.getenv("DEPLOYMENT_NAME")
API_VERSION = "2025-03-01-preview"
SESSION_ID = "cli_chat_session_1"


if not all([AZURE_API_KEY, AZURE_ENDPOINT, DEPLOYMENT_NAME]):
    print("❌ ERROR: Missing required environment variables (AZURE_OPENAI_KEY, ENDPOINT_URL, or DEPLOYMENT_NAME).")
    exit()

try:
    llm = AzureChatOpenAI(
        azure_endpoint=AZURE_ENDPOINT,
        openai_api_key=AZURE_API_KEY,
        openai_api_version=API_VERSION,
        azure_deployment=DEPLOYMENT_NAME,
        temperature=0.7,
    )
    print("✅ AzureChatOpenAI initialized successfully.")
except Exception as e:
    print(f"❌ Error initializing AzureChatOpenAI: {e}")
    print("Hint: Please check endpoint, deployment name, and API_VERSION in Azure portal.")
    exit()

# ⚠️ NOTE: The system prompt for create_agent uses a string, not a ChatPromptTemplate.
# We will use the system_prompt argument directly on create_agent.

tools = [product_fetch_tool]

# ⭐️ NEW AGENT CREATION: create_agent replaces both create_tool_calling_agent and AgentExecutor
# It takes the system prompt as a string argument.
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a product assistant. If user asks for a product or product details, call the tool.",
    # verbose=True is often done via configuration in v1.0+, but can be added if needed
)

# ⭐️ NEW INVOCATION: The 'agent' object is now the Runnable that executes the loop.
response = agent.invoke({"messages": [
    {"role": "user", "content": "Get product details of product id 4"}
]})

# The output format of agent.invoke in v1.0 is a message object (AIMessage).
# You need to access the 'content' attribute to print the final answer.
# Assuming the final output is available under the 'output' key in the dictionary
final_message = response.get("output")

if final_message:
    # Now check if the output is a Message object or a simple string
    if hasattr(final_message, 'content'):
        print(final_message.content)
    else:
        # If it's a string, just print it directly
        print(final_message)
else:
    # If using the older AgentExecutor, the output might be the dictionary itself.
    # The output log you provided shows the full internal run trace, which is a dictionary.
    # If the response is the full dictionary, you're not getting the final answer easily.
    # Let's stick with the most direct runnable approach.
    
    # Try the most reliable path for the final answer:
    print(response['messages'][-1].content)
from IPython.utils._process_win32 import system
from sympy.polys.agca.modules import ModuleOrder
import os
from dotenv import load_dotenv
from autogen import AssistantAgent, UserProxyAgent, GroupChat, GroupChatManager

load_dotenv(override=True)

API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "openai/gpt-oss-120b"

# configuring brain (groq)


llm_config = {

    "config_list":[
        {
            'model': MODEL_NAME,
            "api_key" : API_KEY,
            "base_url": "https://api.groq.com/openai/v1"
        }
    ]
}


# creating Tool using agent


data_analyst = AssistantAgent(
    name = 'data_analyst',
    llm_config= llm_config,
    system_message="You analyze data using python when needed."
)


# enable code execution via user proxy

user = UserProxyAgent(
    name = "user",
    human_input_mode="ALWAYS",
    code_execution_config={
        "user_docker": False
    }
)



# defining our agents


manager_agent = AssistantAgent(
    name="manager",
    llm_config=llm_config,
    system_message="You coordinate tasks between agents."
)


groupchat = GroupChat(
    agents=[user, manager_agent, data_analyst],
    messages=[],
    max_round=10
)

manager = GroupChatManager(
    groupchat=groupchat,
    llm_config=llm_config
)


user.initiate_chat(
    manager,
    message="Calculate the average of numbers: 12, 45, 67, 23, 89 and explain the result."
)
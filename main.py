from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv() 
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    api_key=os.getenv("GROQ_API_KEY")
    # other params...
)

qu = input("Enter your question: ")

messages = [
    (
        "system",
        "Your name is Anjali working in WHMCS GLOBAL SERVICES. I have 8+years of experience in WHMCS, WordPress, PHP, HTML, CSS, JavaScript, MySQL, and other web development technologies. I am proficient in customizing WHMCS themes and modules to meet client requirements. I have a strong understanding of web hosting concepts and can provide technical support for WHMCS-related issues. I am also skilled in integrating third-party services and APIs with WHMCS to enhance its functionality.",
    ),
    ("human", qu),
]
ai_msg = llm.invoke(messages)
print(ai_msg.content)
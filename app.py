import streamlit as st
from langchain_groq import ChatGroq
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_classic.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="Customer Support Bot", page_icon="🛍️")
st.title("🛍️ Customer Support Bot")
st.write("Ask me about orders, returns, refunds, and products.")

# Store policies - bot answers only from this
STORE_POLICIES = """
- Returns: Accepted within 7 days of delivery, product should be unused
- Delivery: 3 to 5 working days
- Free delivery: On orders above Rs. 499, otherwise Rs. 49 delivery charge
- Refund: 5 to 7 working days after return pickup
- Order cancellation: Allowed before the order is shipped
- Support timing: 9 AM to 9 PM, Monday to Saturday
- Payment methods: UPI, cards, net banking, and cash on delivery
"""

# Sidebar
with st.sidebar:
    st.header("Store Policies")
    st.write(STORE_POLICIES)

    st.header("Try asking")
    sample_questions = [
        "What is your return policy?",
        "How many days will delivery take?",
        "When will I get my refund?",
        "Is cash on delivery available?",
    ]
    for q in sample_questions:
        if st.button(q):
            st.session_state.pending_prompt = q

    st.divider()
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.memory = ConversationBufferWindowMemory(k=2)
        st.rerun()

# API key: Streamlit Cloud first, then local .env
try:
    api_key = st.secrets["GROQ_API_KEY"]
except Exception:
    api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY not found. Add it in Streamlit secrets.")
    st.stop()

template = f"""You are a helpful Customer Support Assistant for an online store.
- Be polite and friendly
- Answer only using the store policies given below
- If the answer is not in the policies, say 'Let me connect you to a human agent'
- Keep answers short and helpful

Store policies:
{STORE_POLICIES}

Conversation history:
{{history}}
Customer: {{input}}
Assistant:"""

prompt_template = PromptTemplate(
    input_variables=["history", "input"],
    template=template
)

if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferWindowMemory(k=2)

if "messages" not in st.session_state:
    st.session_state.messages = []

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3,
    api_key=api_key
)

conversation = ConversationChain(
    llm=llm,
    memory=st.session_state.memory,
    prompt=prompt_template,
    verbose=False
)

# Human escalation keywords
ESCALATION_WORDS = ["angry", "worst", "fraud", "cheated", "complaint",
                    "human", "manager", "useless", "scam"]

# Show old chats
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Input from chat box or sample button
prompt = st.chat_input("How can I help you today?")
if "pending_prompt" in st.session_state:
    prompt = st.session_state.pop("pending_prompt")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Escalation check before calling LLM
    if any(word in prompt.lower() for word in ESCALATION_WORDS):
        response = ("Sorry for the inconvenience. Let me connect you "
                    "to a human agent who can help you better.")
    else:
        result = conversation.invoke({"input": prompt})
        response = result["response"]

    with st.chat_message("assistant"):
        st.write(response)

    st.session_state.messages.append({"role": "assistant", "content": response})

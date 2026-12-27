# Customer Support Chatbot with Conversation Memory

A customer support chatbot for an online store, built with Python, LangChain, Groq LLM and Streamlit.

Unlike a normal chatbot, this bot remembers the last few messages in the conversation, so customers can ask follow-up questions naturally.

**Live Demo:** https://customer-support-chatbot-with-conversation-memory.streamlit.app/

**GitHub Repository:** https://github.com/NITHINREDDYDIDDAKUNTLA/Customer-Support-Chatbot-with-Conversation-Memory

## What this app does

- Answers customer questions about orders, delivery, returns, refunds and payments
- Remembers the last 2 exchanges using conversation memory, so follow-up questions work
- Answers only from fixed store policies given in the prompt, which reduces wrong or made-up answers
- Detects angry customers using escalation keywords and connects them to a human agent instead of arguing

## Features

- Chat interface built with Streamlit chat components
- Store policies shown in the sidebar for transparency
- Sample question buttons so users know what to ask
- Clear Chat button that resets both the chat and the memory
- Human escalation for complaints and negative messages

## How memory works

I used `ConversationBufferWindowMemory` with `k=2`. This means only the last 2 question-answer pairs are sent to the LLM with every new message.

Example:
- Customer: What is your return policy?
- Bot: Returns are accepted within 7 days.
- Customer: And how many days for the refund after that?
- Bot understands "that" means the return, because of memory.

I kept k=2 instead of full memory to keep the prompt small, responses fast, and API cost low.

## Store Policies Used

- Returns: Within 7 days of delivery
- Delivery: 3 to 5 working days, free above Rs. 499
- Refund: 5 to 7 working days after return pickup
- Cancellation: Allowed before shipping
- Support timing: 9 AM to 9 PM, Monday to Saturday

## Tech Stack

- Python
- Streamlit
- LangChain
- Groq LLM (openai/gpt-oss-20b)
- ConversationBufferWindowMemory

## How to run this project

1. Clone the repo
   ```bash
   git clone https://github.com/NITHINREDDYDIDDAKUNTLA/Customer-Support-Chatbot-with-Conversation-Memory.git

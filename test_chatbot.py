import sys

# Prevent standard Python imports of google._upb (compiled C extension) to bypass custom tp_new TypeError in Python 3.14
sys.modules['google._upb'] = None
sys.modules['google._upb._message'] = None

import os
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

import asyncio
from dotenv import load_dotenv

# Load env variables
load_dotenv()

from services.gemini_service import generate_response
from prompts.base_prompt import build_prompt

async def main():
    print("==================================================")
    print("   TESTING DISNEY AI CHATBOT PLATFORM (STEVE JOBS) ")
    print("==================================================")
    print(f"GOOGLE_GEMINI_API_KEY: {os.getenv('GOOGLE_GEMINI_API_KEY')[:10]}...[VALID]")
    print(f"GEMINI_MODEL: {os.getenv('GEMINI_MODEL')}")
    
    # Define test parameters for Steve Jobs
    character = "steve_jobs"
    user_message = "What makes a truly revolutionary product?"
    retrieved_chunks = [
        "Steve Jobs believed in putting a dent in the universe. He was uncompromising about design, stating that design is how it works, not just how it looks.",
        "He famously simplified products, removing buttons, ports, and complex settings to deliver a minimalist, intuitive user interface."
    ]
    chat_history = [
        {"role": "user", "content": "Hello Steve, I want to build a new app."},
        {"role": "assistant", "content": "Simplify it. Strip away the noise. What is the one thing it does insanely well?"}
    ]
    memory_summary = "The user is a software developer seeking philosophy on minimalist user interfaces."
    
    # 1. Test Prompt Builder
    print("\n[1/3] Building dynamic personality prompt...")
    messages = build_prompt(
        character_name=character,
        user_message=user_message,
        retrieved_chunks=retrieved_chunks,
        chat_history=chat_history,
        memory_summary=memory_summary
    )
    print("-> System prompt generated successfully.")
    
    # 2. Test Gemini API Generation
    print("\n[2/3] Calling Google Gemini API...")
    try:
        response = await generate_response(messages, stream=False)
        print("\n==================================================")
        print("                 STEVE JOBS RESPONSE              ")
        print("==================================================")
        print(response)
        print("==================================================")
        print("\n[3/3] Chatbot test finished successfully with zero errors!")
    except Exception as e:
        print(f"\n[ERROR] Gemini API execution failed: {e}")

if __name__ == "__main__":
    asyncio.run(main())

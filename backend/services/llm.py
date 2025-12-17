import time

# Set to True to use real OpenAI, False for mock responses
USE_OPENAI_LLM = False

if USE_OPENAI_LLM:
    from openai import OpenAI
    from config import settings
    client = OpenAI(api_key=settings.OPENAI_API_KEY)

async def generate_response(
    messages: list,
    context: str = "",
    model: str = "gpt-4o-mini"
) -> tuple[str, float]:
    """
    Generate a response using OpenAI API or mock.
    Returns (response_text, latency_ms)
    """
    start_time = time.time()
    
    if USE_OPENAI_LLM:
        system_prompt = """You are a helpful AI assistant with expertise in finance and technology. 
You have access to retrieved context and user memory to provide personalized responses.
Be concise, accurate, and helpful."""
        
        if context:
            system_prompt += f"\n\nRelevant context:\n{context}"
        
        full_messages = [{"role": "system", "content": system_prompt}] + messages
        
        response = client.chat.completions.create(
            model=model,
            messages=full_messages,
            temperature=0.7,
            max_tokens=1000
        )
        
        response_text = response.choices[0].message.content
    else:
        # Mock response based on user message
        user_message = messages[-1]["content"].lower() if messages else ""
        
        if "machine learning" in user_message or "ml" in user_message:
            response_text = "Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed. It focuses on developing algorithms that can access data and use it to learn for themselves. Key techniques include supervised learning, unsupervised learning, and reinforcement learning."
        elif "rag" in user_message or "retrieval" in user_message:
            response_text = "RAG (Retrieval-Augmented Generation) is a technique that combines information retrieval with text generation. It first retrieves relevant documents from a knowledge base, then uses them as context to generate more accurate and informed responses."
        elif "portfolio" in user_message or "diversif" in user_message:
            response_text = "Portfolio diversification is a risk management strategy that involves spreading investments across various asset classes. A well-diversified portfolio typically includes stocks, bonds, real estate, and other assets to minimize risk while optimizing potential returns."
        elif "federal reserve" in user_message or "interest rate" in user_message:
            response_text = "The Federal Reserve is the central banking system of the United States. It sets monetary policy, including interest rates, which affect borrowing costs, inflation, and overall economic growth."
        elif "invest" in user_message:
            response_text = "Investing involves allocating money with the expectation of generating income or profit. Common investment vehicles include stocks, bonds, mutual funds, ETFs, and real estate. The key is to balance risk and reward based on your financial goals and timeline."
        elif "hello" in user_message or "hi" in user_message or "hey" in user_message:
            response_text = "Hello! I'm your AI assistant powered by RAG (Retrieval-Augmented Generation). I can help you with questions about finance, technology, machine learning, and more. What would you like to know?"
        elif "how are you" in user_message or "how is your day" in user_message:
            response_text = "I'm doing great, thank you for asking! I'm here and ready to help you with any questions. What can I assist you with today?"
        elif "thank" in user_message:
            response_text = "You're welcome! Feel free to ask if you have any other questions."
        elif "help" in user_message:
            response_text = "I can help you with various topics including:\n- Machine learning and AI concepts\n- Financial topics (investing, portfolio diversification)\n- Technology explanations\n- RAG and vector databases\n\nJust ask me anything!"
        else:
            response_text = f"I understand you're asking about '{messages[-1]['content']}'. This is a mock response since OpenAI credits aren't available. Once you add credits to your OpenAI account and set USE_OPENAI_LLM=True, I'll provide intelligent, context-aware responses using GPT-4!"
    
    latency_ms = (time.time() - start_time) * 1000
    
    return response_text, latency_ms

import asyncio
from openai import OpenAI
from app.config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)
MODEL = settings.OPENAI_MODEL

async def ai_summary(title: str, content: str) -> str:
    prompt = f"""
You are an assistant. Summarize the following note briefly (3-5 bullet points or a short paragraph).
Title: {title}
Content: {content}
Output should be concise and useful.
""".strip()

    def _call():
        resp = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
        )
        return resp.choices[0].message.content.strip()
    
    return await asyncio.to_thread(_call)

async def ai_answer(question: str, notes_context: str) -> str:
    
    system_msg = (
        "You are a helpful assistant. Answer ONLY using the provided notes."
        "If the answer is not found, say : 'Not found in your notes' Be concise."
    )
    
    user_msg = f"Question: {question}\n\nNotes Context:\n{notes_context}"
    
    
    def _call():
        resp = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg}
            ],
            temperature=0.0,
        )
        return resp.choices[0].message.content.strip()
    
    return await asyncio.to_thread(_call)
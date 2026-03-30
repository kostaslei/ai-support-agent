from openai import OpenAI


client = OpenAI()

def generate_answer(question, context_chunks):
    context = "\n\n".join(context_chunks)

    prompt = f"""
You are a professional customer support assistant.

Your job is to answer questions using ONLY the provided context.

Rules:
- Be clear and concise
- If the answer is not in the context, say "I don't know"
- Do NOT make up information
- If possible, include specific details (numbers, limits, conditions)
- Keep answers under 3 sentences

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
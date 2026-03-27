from dotenv import load_dotenv
load_dotenv()

import os
from openai import OpenAI
from app.memory.short_term import ShortTermMemory
from app.memory.long_term import LongTermMemory

class Agent:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.short_term = ShortTermMemory()
        self.long_term = LongTermMemory()
        self.model = "gpt-4o-mini"

    async def initialize(self):
        await self.long_term.connect()

    async def chat(self, user_id: str, session_id: str, message: str) -> str:
        # Cargar memorias largas del usuario
        memories = await self.long_term.load(user_id)
        memory_context = ""
        if memories:
            memory_context = "\n".join([f"- {m['content']}" for m in memories])

        # System prompt con memoria larga inyectada
        system_prompt = f"""You are a helpful assistant with memory capabilities.
You remember important information about users across sessions.

What you know about this user:
{memory_context if memory_context else "No previous information about this user yet."}

When the user shares important personal or professional information,
extract and return it at the end of your response in this exact format:
REMEMBER: <the information to remember>

Only add REMEMBER if there is truly relevant information to save."""

        # Cargar historial de sesión activa
        history = await self.short_term.load(session_id)

        # Construir mensajes para OpenAI
        messages = [{"role": "system", "content": system_prompt}]
        for msg in history:
            role = msg["role"]
            content = msg["content"]
            if isinstance(content, str):
                messages.append({"role": role, "content": content})

        # Agregar mensaje actual
        messages.append({"role": "user", "content": message})

        # Llamar a OpenAI
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages
        )
        response_text = response.choices[0].message.content

        # Detectar si hay algo para recordar
        if "REMEMBER:" in response_text:
            parts = response_text.split("REMEMBER:")
            response_text = parts[0].strip()
            memory_content = parts[1].strip()
            await self.long_term.save(user_id, memory_content)

        # Guardar historial actualizado en Redis
        history.append({"role": "user", "content": message})
        history.append({"role": "assistant", "content": response_text})
        await self.short_term.save(session_id, history)

        return response_text

    async def close(self):
        await self.short_term.close()
        await self.long_term.close()
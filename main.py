import os
import re
from dotenv import load_dotenv
from openai import OpenAI



# Izmanto .env failu, lai iegūtu API key
load_dotenv()

# Izmanto API key, lai izsauktu AI modeli
client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ.get("HF_API_KEY")
)



# Nolasa tekstu no text.txt faila
def read_input(file_path="AI_darbs-1/text.txt"):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} does not exist")
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        raise ValueError(f"{file_path} is empty")
    return text

user_text = read_input()
print(f"Teksts no text.txt:\n{user_text}\n")



# Funkcija, kas iegūst atbildi no AI modeļa
def get_model_response(prompt, model="MiniMaxAI/MiniMax-M2:novita"):
    print(f"Gaida atbildi no modeļa: {model}...")
    try:
        completion = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}]
        )
        msg = completion.choices[0].message

        # Iegūst AI atbildi
        if hasattr(msg, "content"):
            text = msg.content
        elif isinstance(msg, dict):
            content = msg.get("content")
            if isinstance(content, dict):
                text = content.get("text") or content.get("content") or ""
            else:
                text = content or ""
        else:
            text = str(completion)

        # Noņem <think>...</think> un atgriež AI atbildi
        clean_text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
        return clean_text.strip()

    except Exception as e:
        return f"[Kļūda saņemot atbildi]: {e}"



# Izvada AI atbildi
print("______ AI atbilde ______\n")
response = get_model_response(user_text)
print(response)



# Ģenerē 4 atslēgvārdus un 3 jautājumus par text.txt saturu
num_keywords = 4
num_questions = 3

keywords_prompt = f"Izveido {num_keywords} atslēgvārdus par šo tekstu:\n\n{user_text}"
questions_prompt = f"Izveido {num_questions} viktorīnas jautājumus par šo tekstu:\n\n{user_text}"
keywords = get_model_response(keywords_prompt)
questions = get_model_response(questions_prompt)

# Izvada rezultātus
print("\n--- ĢENERĒTIE ATSLĒGVĀRDI ---\n")
print(keywords)
print("\n--- ĢENERĒTIE VIKTORĪNAS JAUTĀJUMI ---\n")
print(questions)
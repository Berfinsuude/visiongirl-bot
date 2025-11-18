import os
import base64
from openai import OpenAI


def load_env_vars():
    """
    Load required environment variables for testing.
    """
    return {
        "TELEGRAM_TOKEN": os.getenv("TELEGRAM_TOKEN"),
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
    }


def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing")
    return OpenAI(api_key=api_key)


def generate_gpt_response(history):
    """
    Generate a text response using GPT.
    """
    client = get_openai_client()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=history
    )

    return response.choices[0].message.content


def analyze_photo_with_vision(image_bytes):
    """
    Analyze an image using OpenAI Vision (base64 encoded).
    """
    client = get_openai_client()

    img_b64 = base64.b64encode(image_bytes).decode("utf-8")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Analyze this image."},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{img_b64}"
                        }
                    }
                ]
            }
        ]
    )

    return response.choices[0].message.content

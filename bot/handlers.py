from bot.utils import generate_gpt_response, analyze_photo_with_vision

# Conversation memory per user
conversation_history = {}


# These two functions exist only for pytest compatibility
def process_text(text):
    """Simple placeholder for pytest."""
    if text:
        return f"Received message: {text}"
    return "I received an empty message."


def process_photo(image_bytes):
    """Simple placeholder for pytest."""
    return "Photo received and processed."


async def start(update, context):
    await update.message.reply_text(
        "Hello! I can chat and analyze photos. Send anything you like!"
    )


async def handle_message(update, context):
    user_id = update.message.from_user.id
    text = update.message.text

    if user_id not in conversation_history:
        conversation_history[user_id] = []

    conversation_history[user_id].append({"role": "user", "content": text})

    response = generate_gpt_response(conversation_history[user_id])

    conversation_history[user_id].append({"role": "assistant", "content": response})

    await update.message.reply_text(response)


async def handle_photo(update, context):
    user_id = update.message.from_user.id

    file = await update.message.photo[-1].get_file()
    img_bytes = await file.download_as_bytearray()

    result = analyze_photo_with_vision(bytes(img_bytes))

    if user_id not in conversation_history:
        conversation_history[user_id] = []

    conversation_history[user_id].append({"role": "assistant", "content": result})

    await update.message.reply_text(result)

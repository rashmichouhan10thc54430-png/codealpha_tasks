
import os
import requests
import gradio as gr

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Bengali": "bn"
}

def translate_text(text, source, target):
    url = "https://translate.googleapis.com/translate_a/single"

    params = {
        "client": "gtx",
        "sl": source,
        "tl": target,
        "dt": "t",
        "q": text
    }

    try:
        response = requests.get(
            url,
            params=params,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=20
        )
        response.raise_for_status()

        data = response.json()

        result = "".join(
            part[0] for part in data[0]
            if part and part[0]
        )

        if result:
            return result

        return "Translation unavailable. Please try again."

    except Exception as e:
        print("Google Translation Error:", repr(e))
        return f"Translation Error: {e}"



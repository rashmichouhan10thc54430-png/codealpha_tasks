
import os
import requests
import gradio as gr

print("Welcome to BhashaBridge AI!")
print("Breaking Language Barriers with AI")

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
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=30
        )
        response.raise_for_status()
        data = response.json()

        if data.get("responseStatus") == 200:
            return data["responseData"]["translatedText"]

        return (
            "Translation API Error: "
            + str(data.get("responseDetails", "Please try again later."))
        )

    except Exception as e:
        return f"Translation Error: {e}"

def translate(input_text, source, target):
    if not input_text.strip():
        return "Please enter some text."

    return translate_text(
        input_text,
        languages[source],
        languages[target]
    )

def swap_languages(source, target):
    return target, source

def clear_all():
    return "", ""

with gr.Blocks(theme=gr.themes.Soft()) as demo:

    gr.Markdown("""
    # 🌍 BhashaBridge AI
    ### Breaking Language Barriers with AI
    Your Smart Multilingual Translation Partner
    """)

    with gr.Row():
        source = gr.Dropdown(
            choices=list(languages.keys()),
            value="English",
            label="Translate From"
        )

        target = gr.Dropdown(
            choices=list(languages.keys()),
            value="Hindi",
            label="Translate To"
        )

    swap_btn = gr.Button("🔄 Swap Languages")

    input_text = gr.Textbox(
        label="Enter Your Text",
        placeholder="Type your text here...",
        lines=4
    )

    with gr.Row():
        translate_btn = gr.Button(
            "🌐 Translate",
            variant="primary"
        )
        clear_btn = gr.Button("🧹 Clear")

    output_text = gr.Textbox(
        label="Translated Text",
        lines=4,
        interactive=False
    )

    copy_btn = gr.Button("📋 Copy Translation")

    translate_btn.click(
        fn=translate,
        inputs=[input_text, source, target],
        outputs=output_text
    )

    swap_btn.click(
        fn=swap_languages,
        inputs=[source, target],
        outputs=[source, target]
    )

    clear_btn.click(
        fn=clear_all,
        inputs=[],
        outputs=[input_text, output_text]
    )

    copy_btn.click(
        fn=None,
        inputs=output_text,
        outputs=None,
        js="(text) => { if(text) navigator.clipboard.writeText(text); }"
    )

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)

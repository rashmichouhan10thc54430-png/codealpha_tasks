 
import gradio as gr
import requests

# Available languages
languages = {
    "Auto Detect": "auto",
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


# Translation function
def translate_text(text, source, target):

    if not text.strip():
        return "Please enter some text first."

    if source == target:
        return text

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
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        translated_text = "".join(
            part[0]
            for part in data[0]
            if part[0]
        )

        if translated_text:
            return translated_text

        return "Translation unavailable. Please try again."

    except requests.exceptions.Timeout:
        return "Request timed out. Please try again."

 except requests.exceptions.RequestException as e:
    return f"Translation service error: {str(e)}"
        return "Translation service is temporarily unavailable."

    except Exception as e:
        return f"Error: {str(e)}"


# Main translation function
def translate(input_text, source, target):

    if not input_text.strip():
        return "Please enter some text first."

    return translate_text(
        input_text,
        languages[source],
        languages[target]
    )


# Swap languages
def swap_languages(source, target):

    if source == "Auto Detect":
        return target, "Auto Detect"

    return target, source


# Clear all fields
def clear_fields():

    return "", "", "English", "Hindi"


# Gradio interface
with gr.Blocks() as demo:

    gr.Markdown(
        """
        # 🌍 BhashaBridge AI

        ### Break Language Barriers with Artificial Intelligence

        Translate text between different languages easily and quickly.
        """
    )

    with gr.Row():

        source_language = gr.Dropdown(
            choices=list(languages.keys()),
            value="English",
            label="Source Language"
        )

        swap_button = gr.Button("🔄 Swap Languages")

        target_language = gr.Dropdown(
            choices=list(languages.keys()),
            value="Hindi",
            label="Target Language"
        )

    input_text = gr.Textbox(
        label="Enter Your Text",
        placeholder="Type your text here...",
        lines=5
    )

    translate_button = gr.Button(
        "🌐 Translate Now",
        variant="primary"
    )

    output_text = gr.Textbox(
        label="Translated Text",
        placeholder="Your translation will appear here...",
        lines=5,
    )

    clear_button = gr.Button("🗑️ Clear")

    translate_button.click(
        fn=translate,
        inputs=[
            input_text,
            source_language,
            target_language
        ],
        outputs=output_text
    )

    swap_button.click(
        fn=swap_languages,
        inputs=[
            source_language,
            target_language
        ],
        outputs=[
            source_language,
            target_language
        ]
    )

    clear_button.click(
        fn=clear_fields,
        inputs=[],
        outputs=[
            input_text,
            output_text,
            source_language,
            target_language
        ]
    )

    gr.Markdown(
        """
        ---
        **Made with ❤️ | BhashaBridge AI**
        """
    )


# Launch application
if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=10000
    )

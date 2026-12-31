 

import os
import requests
import gradio as gr

# Supported languages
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


def translate_text(text, source, target):

    if not text.strip():
        return "Please enter some text first."

    if source == target:
        return text

    # First service: Google Translate
    try:
        url = "https://translate.googleapis.com/translate_a/single"

        params = {
            "client": "gtx",
            "sl": source,
            "tl": target,
            "dt": "t",
            "q": text
        }

        response = requests.get(
            url,
            params=params,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        translated_text = "".join(
            part[0]
            for part in data[0]
            if part and part[0]
        )

        if translated_text:
            return translated_text

    except requests.exceptions.RequestException as e:
        print("Google API Error:", repr(e))

    except (ValueError, TypeError, IndexError, KeyError) as e:
        print("Google Response Error:", repr(e))

    # Second service: MyMemory
    if source != "auto":
        try:
            url = "https://api.mymemory.translated.net/get"

            params = {
                "q": text,
                "langpair": f"{source}|{target}"
            }

            response = requests.get(
                url,
                params=params,
                timeout=20
            )

            response.raise_for_status()
            data = response.json()

            if data.get("responseStatus") == 200:
                translated_text = data.get(
                    "responseData", {}
                ).get("translatedText", "")

                if translated_text:
                    return translated_text

            print("MyMemory API Error:", data)

        except requests.exceptions.RequestException as e:
            print("MyMemory Request Error:", repr(e))

        except (ValueError, TypeError, KeyError) as e:
            print("MyMemory Response Error:", repr(e))

    return "Translation service is unavailable right now."
 (
        "Translation service is unavailable right now. "
        "Please try again later."
    )


def translate(input_text, source, target):

    if not input_text or not input_text.strip():
        return "Please enter some text first."

    if not source or not target:
        return "Please select both languages."

    return translate_text(
        input_text,
        languages[source],
        languages[target]
    )


def swap_languages(source, target):

    if source == "Auto Detect":
        return target, "Auto Detect"

    return target, source


def clear_fields():

    return "", "", "Auto Detect", "Hindi"


with gr.Blocks(
    title="BhashaBridge AI"
) as demo:

    gr.Markdown(
        """
        # 🌍 BhashaBridge AI

        ### Break Language Barriers with Artificial Intelligence

        Translate text between different languages easily and quickly.
        """
    )

    with gr.Row():

        source_dropdown = gr.Dropdown(
            choices=list(languages.keys()),
            value="Auto Detect",
            label="Translate From"
        )

        target_dropdown = gr.Dropdown(
            choices=list(languages.keys()),
            value="Hindi",
            label="Translate To"
        )

    with gr.Row():

        input_text = gr.Textbox(
            label="Enter Your Text",
            placeholder="Type your text here...",
            lines=5
        )

        output_text = gr.Textbox(
            label="Translated Text",
            placeholder="Your translation will appear here...",
            lines=5
        )

    with gr.Row():

        translate_button = gr.Button(
            "🌐 Translate",
            variant="primary"
        )

        swap_button = gr.Button(
            "🔄 Swap Languages"
        )

        clear_button = gr.Button(
            "🗑️ Clear"
        )

    translate_button.click(
        fn=translate,
        inputs=[
            input_text,
            source_dropdown,
            target_dropdown
        ],
        outputs=output_text
    )

    swap_button.click(
        fn=swap_languages,
        inputs=[
            source_dropdown,
            target_dropdown
        ],
        outputs=[
            source_dropdown,
            target_dropdown
        ]
    )

    clear_button.click(
        fn=clear_fields,
        inputs=[],
        outputs=[
            input_text,
            output_text,
            source_dropdown,
            target_dropdown
        ]
    )

    gr.Markdown(
        """
        ---
        **BhashaBridge AI** | Breaking Language Barriers 🌍
        """
    )


if __name__ == "__main__":

    port = int(os.environ.get("PORT", 10000))

    demo.launch(
        server_name="0.0.0.0",
        server_port=port
    )

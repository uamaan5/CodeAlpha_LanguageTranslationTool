# CodeAlpha Language Translation Tool

A responsive Streamlit translation application built for **CodeAlpha AI Internship – Task 1**.

## Features
- Source and target language selection (including automatic source detection)
- Translation through `deep-translator` / Google Translate service
- Clear translation output
- Download translated text
- Optional text-to-speech playback
- Input validation and friendly error handling

## Tech stack
Python · Streamlit · deep-translator · gTTS

## Run locally
```bash
git clone https://github.com/uamaan5/CodeAlpha_LanguageTranslationTool.git
cd CodeAlpha_LanguageTranslationTool
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL shown by Streamlit (usually http://localhost:8501).

## Notes
- An internet connection is required for translation and speech generation.
- The translation service is provided by a third-party service; availability and language support may change.
- Do not place API keys or personal credentials in source control.

## CodeAlpha task mapping
| Requirement | Implementation |
|---|---|
| Text input | Streamlit text area |
| Source/target language | Language selectors |
| Translation API | `GoogleTranslator` |
| Display translated text | Translation result panel |
| Optional usability feature | Download and text-to-speech |

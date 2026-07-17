import google.generativeai as genai
import gradio as gr

genai.configure(api_key="GOOGLE_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

def review_code(code, input_programming_language, output_programming_language):
    prompt = f"""
Review this code from {input_programming_language} and provide the review in {output_programming_language}.

Provide:
1. Summary
2. Bugs
3. Performance Improvements
4. Code Style
5. Security Issues
6. Improved Code
7. Rating out of 10

Code:
{code}
"""

    response = model.generate_content(prompt)
    return response.text

demo = gr.Interface(
    fn=review_code,
    inputs=[
        gr.Textbox(lines=15, label="Code"),
        gr.Dropdown(
            ["Python", "Java", "HTML", "CSS"],
            label="Input Programming Language"
        ),
        gr.Dropdown(
            ["Python", "Java", "HTML", "CSS"],
            label="Output Programming Language"
        ),
    ],
    outputs="markdown",
    title="AI Code Review (Gemini)"
)

demo.launch()

#!/usr/bin/env python3

import argparse
import os
import subprocess
import os
import subprocess
from google import genai
from google.genai import types
from pdflatex import PDFLaTeX
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()

def generate_resume_content(background, job_description, template):
    """
    Generates the resume content using an LLM.
    """
    prompt = f"""Based on the following background information and job description, please generate a one-page resume in LaTeX format. The output should be a single LaTeX string that can be directly compiled.

    **Background Information:**
    {background}

    **Job Description:**
    {job_description}

    **LaTeX Template:**
    {template}

    Please fill in the template with the candidate's information, tailored to the job description. The final resume must not exceed one page. Also do not give resume in a latex code block instead just give plain text for latex code.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(thinking_budget=0), # Disables thinking
            system_instruction="You are an expert latex resume editor who specializes in writing resumes for Software Engineering and ML Engineering candidates." 
        ),
    )
    print(response.text)
    return response.text

def create_latex_resume(content, output_path):
    """
    Creates a LaTeX resume from the generated content.
    """
    with open(output_path, "w") as f:
        f.write(content)

def compile_latex_to_pdf(latex_file):
    """
    Compiles a LaTeX file to PDF and returns the page count.
    """
    pdfl = PDFLaTeX.from_texfile(latex_file)
    pdf, log, completed_process = pdfl.create_pdf(keep_pdf_file=True, keep_log_file=True)
    return 1

def main():
    print(os.getcwd())
    parser = argparse.ArgumentParser(description="Generate a one-page LaTeX resume.")
    parser.add_argument("background", help="Path to the candidate's background file.")
    parser.add_argument("job_description", help="Path to the job description file.")
    parser.add_argument("-o", "--output", default="resume.tex", help="Output LaTeX file name.")
    args = parser.parse_args()

    with open(args.background, "r") as f:
        background = f.read()

    with open(args.job_description, "r") as f:
        job_description = f.read()

    with open("../templates/resume_template.tex", "r") as f:
        template = f.read()

    page_count = 2  # Initial page count assumption
    while page_count > 1:
        resume_content = generate_resume_content(background, job_description, template)
        create_latex_resume(resume_content, args.output)
        page_count = compile_latex_to_pdf(args.output)

        if page_count > 1:
            print("Resume is longer than one page. Re-generating...")

    print(f"Successfully generated a one-page resume: {args.output}")

if __name__ == "__main__":
    main()

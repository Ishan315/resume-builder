# Resume Builder

This CLI tool generates a one-page LaTeX resume from a candidate's background and a job description.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/resume-builder.git
   cd resume-builder
   ```

2. **Install the required Python libraries:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install LaTeX and pdfinfo:**
   This tool requires a LaTeX distribution (like TeX Live, MiKTeX, or MacTeX) and `pdfinfo` (part of the Poppler PDF utilities) to be installed on your system.

4. **Set up your OpenAI API key:**
   - Create a `.env` file in the root of the project directory.
   - Add your OpenAI API key to the `.env` file:
     ```
     OPENAI_API_KEY=your-api-key
     ```

## Usage

To generate a resume, run the `main.py` script with the paths to the candidate's background file and the job description file:

```bash
./src/main.py path/to/background.txt path/to/job_description.txt
```

**Optional arguments:**

- `-o` or `--output`: Specify the output LaTeX file name (e.g., `my_resume.tex`). Defaults to `resume.tex`.

**Example:**

```bash
./src/main.py examples/background.txt examples/job_description.txt -o my_resume.tex
```

This will generate `my_resume.tex` and compile it to `my_resume.pdf`.

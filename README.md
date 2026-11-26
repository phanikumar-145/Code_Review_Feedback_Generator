# AI Code Review and Feedback Generator

## Project Overview

The AI Code Review and Feedback Generator is an application that uses Large Language Models to analyze Python code and provide automated code review feedback.

Users can paste their Python code into the application. The system analyzes the submitted code and generates detailed errors, improvement suggestions, corrected code, and an overall code quality assessment.

The application uses Llama 3.1 through the Groq API, LangChain for LLM orchestration, and Pydantic for structured output validation.

The frontend is developed using Streamlit, providing an interactive interface for submitting code and viewing review results.

## Key Features

- Automated Python code review using an LLM.
- Identification of potential syntax errors, bugs, and coding issues.
- Detailed error descriptions.
- Suggestions for improving code quality and readability.
- AI-generated corrected code.
- Overall code quality assessment.
- Structured AI responses using Pydantic.
- Interactive Streamlit interface.
- LangChain-based LLM integration.
- Error handling for AI response and parsing failures.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Large Language Model | Llama 3.1 8B Instant |
| LLM Provider | Groq |
| LLM Orchestration | LangChain |
| Structured Output | Pydantic |
| Configuration | Python dotenv |

## Project Architecture

The application follows a simple frontend and backend structure.

1. The user enters Python code in the Streamlit application.
2. The frontend passes the submitted code to the backend function.
3. The backend creates a LangChain processing pipeline.
4. The prompt instructs the LLM to act as a senior Python developer and review the submitted code.
5. Groq processes the prompt using the Llama 3.1 model.
6. Pydantic Output Parser validates and structures the response.
7. The backend returns the review results.
8. Streamlit displays errors, suggestions, corrected code, and the overall quality assessment.

## Project Structure

```text
Code_Review_Feedback_Generator/
|
├── app.py
├── main.py
├── .gitignore
└── README.md
```

### File Description

| File | Description |
|---|---|
| app.py | Streamlit frontend for submitting Python code and displaying review results. |
| main.py | Backend logic for Groq integration, LangChain processing, and structured output generation. |
| .gitignore | Specifies files and folders that should not be tracked by Git. |
| README.md | Project documentation. |

## How the Code Review Works

### 1. Code Input

Users paste their Python source code into the Streamlit text area.

### 2. Prompt Engineering

The backend uses role-based prompting to instruct the LLM to behave like a senior Python developer.

The model is instructed to analyze:

- Syntax errors.
- Programming bugs.
- Code quality issues.
- Readability.
- Efficiency.
- Python coding practices.

### 3. LLM Processing

The application uses Groq's Llama 3.1 8B Instant model to analyze the submitted code.

The LangChain pipeline connects the prompt, language model, and output parser.

### 4. Structured Output Generation

Pydantic defines the expected response structure through the following fields:

| Field | Description |
|---|---|
| detailed_errors | List of identified code errors with explanations. |
| improvement_suggestions | Recommendations for improving the code. |
| code_quality_level | Overall quality classification. |
| fixed_code | AI-generated corrected version of the submitted code. |
| review_summary | Summary of the code review. |

### 5. Result Display

The Streamlit application displays the generated review in separate sections.

Users can compare the identified issues with the corrected code.

## Application Interface

The application provides the following sections:

### Code Input

A text area where users can paste their Python source code.

### Identified Errors

Displays the errors identified by the AI model.

### Improvement Suggestions

Provides recommendations to improve code readability, efficiency, and coding practices.

### Corrected Code

Displays the AI-generated corrected version with Python syntax highlighting.

### Code Quality Assessment

Displays the overall code quality level returned by the model.

### Review Summary

Provides a concise summary of the analysis.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/phanikumar-145/Code_Review_Feedback_Generator.git
```

### 2. Navigate to the Project Directory

```bash
cd Code_Review_Feedback_Generator
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install streamlit python-dotenv langchain langchain-groq langchain-core pydantic
```

### 5. Configure the Groq API Key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your actual Groq API key.

Never upload your real API key to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Example Input

```python
def add_numbers(a, b):
    result = a + b
    print("Result:", result)

add_numbers(10)
```

## Expected Review Output

The AI reviewer should examine the function call and identify that the required second argument is missing.

It may provide:

- An explanation of the error.
- A suggestion to provide both arguments.
- A corrected function call.
- An overall code quality assessment.
- A summary of the review.

The actual feedback depends on the model response.

## Future Improvements

- Support additional programming languages such as Java, JavaScript, and C++.
- Add code complexity analysis.
- Integrate static analysis tools such as Pylint and Flake8.
- Add security vulnerability detection.
- Provide line-by-line code review comments.
- Add code quality scoring with defined evaluation criteria.
- Allow users to upload Python files.
- Add downloadable code review reports.
- Add review history and comparison between code versions.
- Add unit test generation.

## Important Note

This application uses an LLM to generate code review feedback. Its suggestions and corrected code should be manually reviewed and tested before being used in production.

The generated feedback is not guaranteed to identify every bug, security issue, or logical error.

## Author

**Phani Kumar**

AI/ML and Generative AI Developer

GitHub: https://github.com/phanikumar-145

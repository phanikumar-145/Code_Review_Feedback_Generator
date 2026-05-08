import os
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

# Load API keys from the .env file
load_dotenv()

# --- STEP 1: Define the Pydantic Schema ---
# This class acts as a template for the AI. 
# It forces the LLM to return data in this exact structure.
class CodeReview(BaseModel):
    detailed_errors: List[str] = Field(
        description="A list of specific code errors with line numbers, e.g., 'Line 5: IndentationError - Expected an indented block'"
    )
    improvement_suggestions: List[str] = Field(
        description="Suggestions for making the code more efficient, readable, or Pythonic."
    )
    code_quality_level: str = Field(
        description="Categorize the code as 'Low', 'Medium', or 'High'."
    )
    fixed_code: str = Field(
        description="The full, corrected version of the code provided by the user."
    )
    review_summary: str = Field(
        description="A concise summary of the overall review."
    )

# --- STEP 2: Configure LangChain & Groq ---
def get_review_chain():
    """Sets up the LangChain components: Prompt -> LLM -> Parser."""
    
    # Initialize the Groq LLM (Role-Based & Instruction-Based via settings)
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0,  # Temperature 0 ensures consistent, logical reviews
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

    # Initialize the Pydantic Output Parser
    # This turns the raw AI string into a clean Python object
    parser = PydanticOutputParser(pydantic_object=CodeReview)

    # Define the Prompt Template
    # Technique: Role-Based (Senior Dev) + Instruction-Based (Rules)
    prompt = ChatPromptTemplate.from_template(
        """You are a strict Senior Python Developer and Code Reviewer.
        Your task is to analyze the code provided for syntax errors, bugs, and style issues.
        
        {format_instructions}
        
        User Code to Analyze:
        {code}
        """
    )
    
    # Injecting the JSON format instructions required by Pydantic
    prompt = prompt.partial(format_instructions=parser.get_format_instructions())

    # Build the LangChain (using LangChain Expression Language - LCEL)
    return prompt | llm | parser

# --- STEP 3: The Execution Function ---
def run_code_review(user_code: str):
    """Invokes the chain and handles potential parsing errors."""
    try:
        chain = get_review_chain()
        # Zero-Shot: We pass the code directly without giving previous examples
        result = chain.invoke({"code": user_code})
        return result.dict() # Convert the Pydantic object to a standard Python dictionary
    except Exception as e:
        # Fallback dictionary if the AI or Parser fails
        return {
            "detailed_errors": [f"System Error: {str(e)}"],
            "improvement_suggestions": ["Ensure your code is valid Python syntax or check API limits."],
            "code_quality_level": "N/A",
            "fixed_code": "# Analysis failed. Please try again.",
            "review_summary": "An error occurred during the review process."
        }
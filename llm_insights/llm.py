from langchain.chains import LLMChain
from langchain.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.output_parsers import PydanticOutputParser
import os
from dotenv import load_dotenv
from llm_insights.models import ReviewInsight, ProductInsight
from enum import Enum
import json

load_dotenv()

def run_llm(prompt_text, data, pydantic_model):
    parser = PydanticOutputParser(pydantic_object=pydantic_model)
    format_instructions = parser.get_format_instructions()

    prompt = ChatPromptTemplate.from_template(
        prompt_text + "\n{format_instructions}"
    )

    llm_model = os.getenv("LLM_MODEL", "gemini-2.0-flash")
    llm = ChatGoogleGenerativeAI(model=llm_model)

    chain = prompt | llm | parser

    # Run chain (pass variables)
    result = chain.invoke({**data, "format_instructions": format_instructions})
    
    # Convert Pydantic model to dict
    result_dict = result.model_dump()  # dict

    # Recursively convert Enums to strings
    def serialize(obj):
        if isinstance(obj, Enum):
            return obj.value
        elif isinstance(obj, dict):
            return {k: serialize(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [serialize(v) for v in obj]
        else:
            return obj

    result_serializable = serialize(result_dict)
    return result_serializable

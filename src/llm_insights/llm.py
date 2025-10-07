from langchain.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.output_parsers import PydanticOutputParser
from llm_insights.utils import serialize
from constants import LLM_MODEL


def get_llm():
    return ChatGoogleGenerativeAI(model=LLM_MODEL)

def run_llm(prompt_text, data, pydantic_model):
    parser = PydanticOutputParser(pydantic_object=pydantic_model)
    format_instructions = parser.get_format_instructions()

    prompt = ChatPromptTemplate.from_template(
        prompt_text + "\n{format_instructions}"
    )
    llm = get_llm()

    chain = prompt | llm | parser

    # Run chain (pass variables)
    result = chain.invoke({**data, "format_instructions": format_instructions})
    
    # Convert Pydantic model to dict
    result_dict = result.model_dump()  # dict


    result_serializable = serialize(result_dict)
    return result_serializable

from langchain.output_parsers import PydanticOutputParser
from langchain.prompts import ChatPromptTemplate
from langchain.schema import SystemMessage, HumanMessage

def run_llm(llm, pydantic_model, system_msg="", human_msg="", parameters={}):
    parser = PydanticOutputParser(pydantic_object=pydantic_model)
    format_instructions = parser.get_format_instructions()

    system_msg += f"Format Instruction: \n {format_instructions}"

    system_msg = SystemMessage(content=system_msg)
    human_msg = HumanMessage(content=human_msg)


    prompt = ChatPromptTemplate.from_messages([system_msg, human_msg])
    
    chain = prompt | llm | parser

    result = chain.invoke({
        **parameters,
        "format_instructions": format_instructions,
    })

    
    return result



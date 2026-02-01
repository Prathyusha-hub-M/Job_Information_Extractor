from pydantic import BaseModel, Field
from dotenv import load_dotenv

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

class jobinfo(BaseModel):
        job_name: str = Field(description="Job title or role name")
        years_of_experience: str = Field(description="Years of experience required")
        responsibilities: list[str] = Field(description="Key job responsibilities")


parser = PydanticOutputParser(pydantic_object=jobinfo)

prompt = PromptTemplate.from_template(
                '''
        Extract the following from the following text below

        Text:
        {text}

        {format_instructions}
        ''', partial_variables={
                "format_instructions":parser.get_format_instructions()
        }
        )

llm=ChatGroq(model="groq/compound-mini")
chain = prompt | llm | parser





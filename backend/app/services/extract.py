from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from backend.app.config import OpenAISettings
from typing import Annotated
from pydantic import SkipValidation
from abc import ABC, abstractmethod
from langchain_core.prompts import PromptTemplate
from langchain_core.utils.pydantic import TBaseModel


class Extractor(ABC):
    @abstractmethod
    def __init__(
        self,
        pydantic_object: Annotated[type[TBaseModel], SkipValidation()],
        system_prompt: str,
    ):
        pass

    @abstractmethod
    def extract(self, text: str):
        pass


class ExtractorOpenAI(Extractor):
    def __init__(
        self,
        pydantic_object: Annotated[type[TBaseModel], SkipValidation()],
        system_prompt: str,
    ):
        self.config = OpenAISettings()
        self.llm = ChatOpenAI(
            model_name=self.config.MODEL_NAME, openai_api_key=self.config.API_KEY
        )
        self.output_parser = PydanticOutputParser(pydantic_object=pydantic_object)
        self.prompt_template = PromptTemplate(
            template=system_prompt + "\n{input}" + "\n{output_parser}",
            input_variables=["input"],
            partial_variables={
                "output_parser": self.output_parser.get_format_instructions()
            },
        )
        self.chain = self.prompt_template | self.llm | self.output_parser

    def extract(self, text: str):
        extracted_data = self.chain.invoke({"input": text})
        return extracted_data

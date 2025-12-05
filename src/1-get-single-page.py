from docling.document_converter import DocumentConverter
from openai import OpenAI
from pydantic import BaseModel, HttpUrl
from dotenv import load_dotenv
import os
from rich import print

load_dotenv()


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
converter = DocumentConverter()

MODEL = "gpt-4.1-nano"

# ------------------------------------------------------------
# Define the output model
# ------------------------------------------------------------

class Source(BaseModel):
    url: HttpUrl


class Summary(BaseModel):
    summary: str


# ------------------------------------------------------------
# Extract content from a web page
# ------------------------------------------------------------

test_url = "https://www.europarl.europa.eu/topics/en/article/20230601STO93804/eu-ai-act-first-regulation-on-artificial-intelligence"

source = Source(url=test_url)
page_content = converter.convert(str(source.url))
markdown_content = page_content.document.export_to_markdown()
print(markdown_content)


# ------------------------------------------------------------
# Generate summary using OpenAI response API
# ------------------------------------------------------------

response = client.responses.parse(
    model=MODEL,
    input=f"Please give a short summary of this website content:\n\n{markdown_content}",
    instructions=f"You are an assistant that retrieves the content of a web page and answers questions about it.",
    text_format=Summary,
)

result = response.output[-1].content[-1].parsed
print(result.summary)

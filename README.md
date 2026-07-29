# BOM Extractor

A lightweight Python tool that uses Large Language Models to extract structured Bill of Materials (BOM) data from unstructured text and emails. 

Engineers often send hardware requests in messy, conversational formats. This wrapper takes raw HTML or text and reliably outputs a clean JSON array of Manufacturer Part Numbers (MPNs) and quantities.

## Features
*Works with OpenAI, Anthropic, Gemini, or local open-source models.
*Automatically strips out markdown formatting to ensure a strict JSON return.
*Uses BeautifulSoup to strip HTML tags and prevent context window overflow.

## Usage

1. Copy `parser.py` into your project.
2. Update the `_call_llm` method with your preferred LLM provider.
3. Pass your email string to `extract_from_html()`.

```python
from parser import BOMExtractor

parser = BOMExtractor()
bom_list = parser.extract_from_html("<p>Pls 4 50 STM32F405 microcontrollers need it by tmr thx.</p>")

print(bom_list)
# Output: [{"mpn": "STM32F405", "qty": 50}]
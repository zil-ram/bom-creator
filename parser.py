import json
from bs4 import BeautifulSoup

class BOMExtractor:
    """
    A tool to extract a list of parts and quantities from normal text.
    You can use any LLM by updating the _call_llm method.
    """
    
    def _call_llm(self, prompt: str) -> str:
        # Add your LLM API call here. 
        # Ensure your model returns the text output.
        pass

    def extract_from_html(self, html_content: str) -> list[dict]:
        # Read the HTML and pull out just the text
        soup = BeautifulSoup(html_content, 'html.parser')
        clean_text = soup.get_text(separator=' ', strip=True)[:3000]
        
        if not clean_text:
            return []

        prompt = f"""
        Extract a Bill of Materials (BOM) from the following text.
        Identify all manufacturer part numbers (MPNs) and their requested quantities.
        Find part numbers even if they are buried in normal sentences.
        Change word numbers (e.g., "one") and multipliers (e.g., "(X2)") into numbers.
        If no quantity is given, use 1.
        
        CRITICAL INSTRUCTION: Return ONLY a valid JSON array of objects. 
        Example format: [{{"mpn": "XYZ-123", "qty": 5}}]
        
        <INPUT_TEXT>{clean_text[:2000]}</INPUT_TEXT>
        """

        # Get the text response from your LLM
        raw_text = self._call_llm(prompt)
        
        if not raw_text:
            return []
            
        # Clean up extra formatting the LLM might have added around the JSON
        if raw_text.startswith("```json"):
            raw_text = raw_text[7:]
        elif raw_text.startswith("```"):
            raw_text = raw_text[3:]
        if raw_text.endswith("```"):
            raw_text = raw_text[:-3]
            
        try:
            parsed_json = json.loads(raw_text.strip())
            return parsed_json if isinstance(parsed_json, list) else []
        except Exception as e:
            print(f"Extraction Error: {e}")
            return []

# Example
if __name__ == "__main__":
    sample_email = """
    <html><body>
    <p>Hey team :3,</p>
    <p>Can we rush an order for a new prototype? I am going to need 500 of the STM32F405RGT6 microcontrollers.</p>
    <p>Also grab a few CR2032 batteries (x 10) and one ESP32-WROOM-32D module.</p>
    <p>Need it by tmr pls n thx!</p>
    </body></html>
    """
    
    extractor = BOMExtractor()
    # This will not run until you add your LLM code to the _call_llm method.
    result = extractor.extract_from_html(sample_email)
    print(json.dumps(result, indent=2))
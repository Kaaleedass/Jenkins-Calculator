
import os
import base64
from openai import OpenAI

# Read API key from environment variable
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-image-2.6-flare"



prompt = """
Create a professional 3D infographic explaining AWS Bedrock Agents.

Show:
- User asking a question
- AI Agent processing the request
- Foundation Model
- Knowledge Base
- Action Groups
- Final response

Use modern blue technology colors, clean layout,
professional 3D icons and readable labels.
"""

try:
    print("Generating image...")

    response = client.images.generate(
        model=MODEL,
        prompt=prompt,
        size="1024x1024",
        quality="medium",
        n=1
    )

    image_data = response.data[0].b64_json

    with open("gpt_flare_test.png", "wb") as f:
        f.write(base64.b64decode(image_data))

    print("SUCCESS! Image generated.")
    print("Saved as: gpt_flare_test.png")

except Exception as e:
    print("IMAGE GENERATION FAILED")
    print("Error:", str(e))

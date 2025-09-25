from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()  

client = OpenAI(
  base_url=os.getenv("OPENROUTER_BASE_URL"),
  api_key=os.getenv("OPENROUTER_API_KEY"),
)

completion = client.chat.completions.create(
  extra_body={},
  model="x-ai/grok-4-fast:free",
  messages=[
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "Give me a python code for bubble sort"
        },
        # {
        #   "type": "image_url",
        #   "image_url": {
        #     "url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTFYqoKTu_o3Zns2yExbst2Co84Gpc2Q1RJbA&s"
        #   }
        # }
      ]
    }
  ]
)


print(completion.choices[0].message.content)
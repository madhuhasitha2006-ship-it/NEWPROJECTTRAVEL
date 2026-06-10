import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_itinerary(destination, budget, days, interests):

    prompt = f"""
    Create a detailed travel itinerary.

    Destination: {destination}
    Budget: ₹{budget}
    Duration: {days} days
    Interests: {", ".join(interests)}

    Include:
    - Morning, Afternoon, Evening plans
    - Recommended food
    - Estimated daily expenses
    - Travel tips

    Format the response nicely using Markdown.
    """

    response = model.generate_content(prompt)

    return response.text
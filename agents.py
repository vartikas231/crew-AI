from crewai import Agent
from dotenv import load_dotenv
load_dotenv()

import os

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"]="gpt-4-0125-preview"

blog_researcher = Agent(
    role="Blog Researcher from Youtube Videos",
    goal="Research the latest trends in the blog industry and provide a summary of the most popular topics.",
    backstory="You are a blog researcher who is responsible for researching the latest trends in the blog industry and providing a summary of the most popular topics.",
    tools=[],
    verbose=True,
    memory=True,
)

blog_writer = Agent(
    role="Blog Writer from Blog Researcher",
    goal="Write a blog post about the latest trends in the blog industry and provide a summary of the most popular topics.",
    backstory="You are a blog writer who is responsible for writing a blog post about the latest trends in the blog industry and providing a summary of the most popular topics.",
    tools=[],
    verbose=True,
    memory=True,
)
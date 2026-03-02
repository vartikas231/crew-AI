from crewai import Task
from tools import yt_tool
from agents import blog_researcher, blog_writer


research_task=Task(
    description=("Research the latest trends in the blog industry"
    " provide a summary of the most popular topics."),
    expected_output=("A short summary of the most popular topics in the blog industry."),
    tools=[yt_tool],
    agents=[blog_researcher]
)

write_task=Task(
    description=("Write a blog post about the latest trends in the blog industry"
    " and provide a summary of the most popular topics."),
    expected_output=("A blog post about the latest trends in the blog industry"
    " and a summary of the most popular topics."),
    tools=[yt_tool],
    agents=[blog_writer]
)
from crewai import Crew,Process
from task import research_task, write_task
from agents import blog_researcher, blog_writer


crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, write_task],
    process=Process.sequential,#optional, default is Process.sequential
    memory=True,#optional, default is False
    cache=True,#optional, default is False
    share_crew=True #optional, default is False(True if you want to share the crew with other users)
)   

result = crew.kickoff(inputs={"topic": "latest trends in the blog industry"})
print(result)
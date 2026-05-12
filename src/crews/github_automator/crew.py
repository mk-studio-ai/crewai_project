from crewai import Crew, Process
from .agents import GithubAgents
from .tasks import GithubTasks

class GithubAutomatorCrew:
    """
    Orchestration class for the GitHub Automator crew.
    Connects Agents (agents.py) and Tasks (tasks.py) into a unified workflow.
    """
    
    def __init__(self):
        # Initialize agent and task providers
        self.agents_provider = GithubAgents()
        self.tasks_provider = GithubTasks()

    def crew(self) -> Crew:
        """Creates an instance of the crew to execute the automation process."""
        
        # 1. Instantiate specific agents
        analyst = self.agents_provider.code_analyst()
        writer = self.agents_provider.documentation_writer()

        # 2. Instantiate tasks and assign them to the respective agents
        analysis_task = self.tasks_provider.analyze_code_task(analyst)
        documentation_task = self.tasks_provider.write_readme_task(writer)

        # 3. Return the configured crew
        return Crew(
            agents=[analyst, writer],
            tasks=[analysis_task, documentation_task],
            process=Process.sequential,  # Sequential execution: analysis must complete before writing starts
            verbose=True
        )
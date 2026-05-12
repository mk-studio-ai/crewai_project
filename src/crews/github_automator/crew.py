from crewai import Crew, Process
from .agents import GithubAgents
from .tasks import GithubTasks

class GithubAutomatorCrew:
    """
    To jest klasa zarządzająca załogą GitHub Automator.
    Spina Agentów (agents.py) i Zadania (tasks.py) w jeden proces.
    """
    
    def __init__(self):
        # Inicjalizujemy dostawców agentów i zadań
        self.agents_provider = GithubAgents()
        self.tasks_provider = GithubTasks()

    def crew(self) -> Crew:
        """Tworzy instancję załogi do wykonania automatyzacji."""
        
        # 1. Pobieramy konkretnych agentów
        analyst = self.agents_provider.code_analyst()
        writer = self.agents_provider.documentation_writer()

        # 2. Pobieramy konkretne zadania, przypisując im agentów
        analysis_task = self.tasks_provider.analyze_code_task(analyst)
        documentation_task = self.tasks_provider.write_readme_task(writer)

        # 3. Zwracamy gotową załogę
        return Crew(
            agents=[analyst, writer],
            tasks=[analysis_task, documentation_task],
            process=Process.sequential,  # Zadania idą po kolei: najpierw analiza, potem pisanie
            verbose=True
        )
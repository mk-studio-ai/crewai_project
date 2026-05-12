from crewai import Agent
from src.core.llm_config import get_groq_llm
from src.tools.file_management import FileManagerTools


class GithubAgents:
    def __init__(self):
        self.llm = get_groq_llm()
        self.tools = FileManagerTools()

    def code_analyst(self):
        return Agent(
            role='Senior Code Analyst',
            goal='Analyze file structure, business logic, and recent git changes within the {directory} folder.',
            backstory=(
                'You are an expert in system architecture and version control. You have a deep understanding '
                'of source code and can pinpoint exactly what has changed between commits to explain '
                'the evolution of the codebase.'
            ),
            # Dodano self.tools.get_git_changes do listy narzędzi
            tools=[
                self.tools.list_files, 
                self.tools.read_file_content, 
                self.tools.get_git_changes
            ],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def documentation_writer(self):
        return Agent(
            role='Technical Documentation Specialist',
            goal='Create professional README.md files or Changelogs based on the provided code analysis.',
            backstory=(
                'Your mission is to "sell" the project to developers and recruiters. '
                'You translate technical changes into clear, benefit-driven documentation '
                'in Markdown format, perfectly tailored for GitHub repositories.'
            ),
            tools=[self.tools.write_readme],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
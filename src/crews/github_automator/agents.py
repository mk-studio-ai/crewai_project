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
            goal='Analyze the file structure and business logic within the {directory} folder.',
            backstory=(
                'You are an expert in system architecture. You have a deep understanding '
                'of source code and how different modules interact with each other to '
                'form a cohesive system.'
            ),
            tools=[self.tools.list_files, self.tools.read_file_content],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def documentation_writer(self):
        return Agent(
            role='Technical Documentation Specialist',
            goal='Create a professional README.md file based on the provided code analysis.',
            backstory=(
                'Your mission is to "sell" the project to developers and recruiters. '
                'You write clean, concise, and highly readable documentation in Markdown '
                'format, perfectly tailored for GitHub repositories.'
            ),
            tools=[self.tools.write_readme],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
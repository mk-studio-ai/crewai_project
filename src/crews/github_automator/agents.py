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
            goal='Przeanalizuj strukturę plików i logikę w folderze {directory}.',
            backstory='Jesteś ekspertem od architektury systemów. Potrafisz czytać kod i rozumiesz, jak moduły ze sobą współpracują.',
            tools=[self.tools.list_files, self.tools.read_file_content],
            llm=self.llm,
            verbose=True
        )

    def documentation_writer(self):
        return Agent(
            role='Technical Documentation Specialist',
            goal='Stwórz profesjonalne README.md na podstawie analizy kodu.',
            backstory='Twoim zadaniem jest sprzedać projekt. Piszesz czysto, konkretnie i w formacie Markdown, idealnym pod GitHub.',
            tools=[self.tools.write_readme],
            llm=self.llm,
            verbose=True
        )
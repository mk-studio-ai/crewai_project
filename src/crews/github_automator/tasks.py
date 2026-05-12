from crewai import Task

class GithubTasks:
    def analyze_code_task(self, agent):
        return Task(
            description='Przejrzyj listę plików w {directory}. Wybierz najważniejsze pliki .py, przeczytaj ich zawartość i opisz, co robi ten projekt.',
            expected_output='Techniczny opis architektury i funkcji projektu.',
            agent=agent
        )

    def write_readme_task(self, agent):
        return Task(
            description=(
                "Based on the analysis provided by the Code Analyst, write a professional "
                "and technical README.md file for the project. "
                "CRITICAL: The entire README.md MUST be written in English. " # Wymuszenie angielskiego
                "Use a clean, modern structure, include installation steps, and explain the "
                "agentic architecture of this project."
            ),
            expected_output="A complete, professional README.md file written in English.",
            agent=agent,
            output_file="output/README.md"
        )
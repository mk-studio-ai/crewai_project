from crewai import Task

class GithubTasks:
    def analyze_code_task(self, agent):
        return Task(
            description=(
                "Use the 'get_git_changes' tool to analyze the current modifications in the code. "
                "Identify which functions, classes, or logic were changed, added, or removed. "
                "Explain the purpose of these specific changes."
            ),
            expected_output="A technical summary of the recent code changes and their impact on the project.",
            agent=agent
        )

    def write_readme_task(self, agent):
        return Task(
            description=(
                "Based on the analysis of the recent changes, write a 'Changelog' or 'Recent Updates' "
                "section for the README.md. "
                "Ensure the documentation reflects the NEW state of the project. "
                "CRITICAL: Write in professional English."
            ),
            expected_output="An updated README.md or a professional Changelog entry summarizing the latest changes.",
            agent=agent,
            output_file="output/CHANGELOG.md" # Możesz zmienić na README.md, jeśli wolisz nadpisywać główny plik
        )
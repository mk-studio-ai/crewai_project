from crewai import Task

class GithubTasks:
    def analyze_code_task(self, agent):
        return Task(
            description=(
                "Examine the list of files in the {directory} directory. "
                "Identify the core .py files, analyze their contents, and "
                "determine the overall purpose and logic of the project."
            ),
            expected_output="A detailed technical description of the project's architecture and core functionalities.",
            agent=agent
        )

    def write_readme_task(self, agent):
        return Task(
            description=(
                "Based on the analysis provided by the Code Analyst, write a professional "
                "and technical README.md file for the project. "
                "CRITICAL: The entire README.md MUST be written in English. "
                "Use a clean, modern structure, include clear installation steps, and "
                "explain the agentic orchestration architecture of this project."
            ),
            expected_output="A complete, professional README.md file written in English.",
            agent=agent,
            output_file="output/README.md"
        )
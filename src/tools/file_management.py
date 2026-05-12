import os
from crewai.tools import tool

class FileManagerTools:

    @tool("list_files")
    def list_files(directory_path: str):
        """Lists all files in the specified directory to provide context for the agent."""
        try:
            files = os.listdir(directory_path)
            return "\n".join(files)
        except Exception as e:
            return f"Error listing files: {e}"

    @tool("read_file_content")
    def read_file_content(file_path: str):
        """Reads the content of a specific file to analyze its logic and structure."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Could not read file: {e}"

    @tool("write_readme")
    def write_readme(content: str):
        """Saves the generated content to README.md in the output folder."""
        output_path = "output/README.md"
        os.makedirs("output", exist_ok=True)
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(content)
            return f"README has been successfully saved to {output_path}"
        except Exception as e:
            return f"Error saving README: {e}"
        
    @tool("get_git_changes")
    def get_git_changes(placeholder: str = None):
        """Fetches the git diff of the current changes to see what has been modified."""
        import subprocess
        try:
            # Pobiera zmiany, które nie zostały jeszcze scommitowane (staged i unstaged)
            result = subprocess.check_output(["git", "diff", "HEAD"], stderr=subprocess.STDOUT).decode("utf-8")
            if not result:
                return "No changes detected since the last commit."
            return result
        except Exception as e:
            return f"Error fetching git diff: {e}"
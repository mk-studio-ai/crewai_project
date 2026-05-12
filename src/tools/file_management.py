import os
from crewai.tools import tool

class FileManagerTools:

    @tool("list_files")
    def list_files(directory_path: str):
        """Listuje wszystkie pliki w podanym folderze, aby agent wiedział, nad czym pracuje."""
        try:
            files = os.listdir(directory_path)
            return "\n".join(files)
        except Exception as e:
            return f"Błąd podczas listowania plików: {e}"

    @tool("read_file_content")
    def read_file_content(file_path: str):
        """Czyta zawartość konkretnego pliku (np. Twojego kodu), aby napisać opis."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Nie udało się przeczytać pliku: {e}"

    @tool("write_readme")
    def write_readme(content: str):
        """Zapisuje wygenerowaną treść do pliku README.md w folderze output."""
        output_path = "output/README.md"
        os.makedirs("output", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"README zostało zapisane w {output_path}"
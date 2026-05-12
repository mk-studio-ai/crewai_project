import os
import logging
from dotenv import load_dotenv
from src.crews.github_automator.crew import GithubAutomatorCrew

# Wczytujemy klucze z .env
load_dotenv()

# Wyciszanie logów litellm (zostawiamy porządek w terminalu)
os.environ["OTEL_SDK_DISABLED"] = "true"
logging.getLogger('litellm').setLevel(logging.CRITICAL)

def run_github_automation():
    print("\n" + "="*50)
    print("🚀 STARTUJĘ AUTOMATYZACJĘ GITHUB / REPO")
    print("="*50 + "\n")
    
    try:
        # Inicjalizacja Twojej nowej załogi
        github_crew = GithubAutomatorCrew().crew()
        
        # Startujemy! Agent dostaje ścieżkę do Twojego folderu src
        result = github_crew.kickoff(inputs={'directory': './src'})
        
        print("\n" + "✅" + " "*2 + "ZAKOŃCZONO POMYŚLNIE")
        print("\nFINALNY RAPORT / README:\n")
        print(result)
        
    except Exception as e:
        print(f"\n❌ WYSTĄPIŁ BŁĄD: {e}")

if __name__ == "__main__":
    run_github_automation()
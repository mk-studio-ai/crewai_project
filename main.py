import os
from src.crews.github_automator.crew import GithubAutomatorCrew

def run():
    """
    Main entry point for the GitHub Automator.
    Initializes the crew and starts the automation process.
    """
    # Ensure the output directory exists
    os.makedirs("output", exist_ok=True)

    print("--- Starting GitHub Automator Crew ---")
    
    try:
        # Initialize the crew
        automator_crew = GithubAutomatorCrew()
        
        # Start the execution (kicking off the analysis and writing tasks)
        result = automator_crew.crew().kickoff(inputs={'directory': './src'})
        
        print("\n\n########################")
        print("## Automation Finished ##")
        print("########################\n")
        print(result)
        
    except Exception as e:
        print(f"❌ AN ERROR OCCURRED: {e}")

if __name__ == "__main__":
    run()
import sys
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
from crew import build_crew

def save_markdown(report: str, company_domain: str):
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    filename = company_domain.replace(".", "_") + "_market_research.md"
    (output_dir / filename).write_text(report, encoding="utf-8")
    print(f"\nReport saved to: {output_dir / filename}\n")

def run_crew_with_retry(company_domain: str, retries: int = 3):
    for attempt in range(retries):
        try:
            print(f"Attempt {attempt + 1} of {retries} for {company_domain}...")
            crew = build_crew(company_domain)
            result = crew.kickoff()
            return result
        except Exception as e:
            print(f"Error on attempt {attempt + 1}: {e}")
            if attempt == retries - 1:
                print("Max retries reached. Exiting.")
                return None
            print("Retrying...")

def main():
    if len(sys.argv) > 1:
        company_domain = sys.argv[1]
    else:
        company_domain = input("Enter company domain (e.g., stripe.com): ").strip()
    
    if not company_domain:
        print("No company domain provided.")
        return

    result = run_crew_with_retry(company_domain)

    if result:
        save_markdown(str(result), company_domain)

if __name__ == "__main__":
    main()
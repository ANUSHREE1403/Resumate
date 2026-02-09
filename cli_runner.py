import argparse
import sys
from pathlib import Path


def run_cli():
    """
    Simple CLI runner for Resumate.

    Usage (from project root):
        python cli_runner.py --file "path/to/resume.pdf" --role "Data Scientist"
    """

    parser = argparse.ArgumentParser(
        description="Resumate ATS CLI - parse a resume and print ATS score."
    )
    parser.add_argument(
        "--file",
        "-f",
        required=True,
        help="Path to the resume file (PDF or DOCX).",
    )
    parser.add_argument(
        "--role",
        "-r",
        default="General ATS Check",
        help=(
            "Role name to score against "
            '(e.g. "Data Scientist", "AI Engineer"). '
            'Use "General ATS Check" for a general review.'
        ),
    )

    args = parser.parse_args()

    resume_path = Path(args.file).expanduser()
    if not resume_path.exists():
        print(f"[ERROR] Resume file not found: {resume_path}")
        sys.exit(1)

    # Ensure we can import from src/
    project_root = Path(__file__).parent
    if str(project_root) not in sys.path:
        sys.path.append(str(project_root))

    try:
        from src.parsing.parser import ResumeParser
        from src.scoring.scorer import ATSScorer
    except ImportError as e:
        print(
            "[ERROR] Could not import internal modules. "
            "Make sure you are running from the project root and have installed dependencies:\n"
            "    pip install -r requirements.txt"
        )
        print(f"Details: {e}")
        sys.exit(1)

    # Read file bytes
    try:
        file_bytes = resume_path.read_bytes()
    except Exception as e:
        print(f"[ERROR] Failed to read file: {e}")
        sys.exit(1)

    # Parse resume
    parser_instance = ResumeParser()
    try:
        parsed = parser_instance.parse(file_bytes, resume_path.name)
    except ImportError as e:
        print("[ERROR] Missing parsing library:")
        print(f"  {e}")
        print("Install all required dependencies with:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR] Failed to parse resume: {e}")
        sys.exit(1)

    # Score resume
    scorer = ATSScorer()
    scores = scorer.score(parsed, role_name=args.role)

    # ---- Console output ----
    print("\n========== Resumate ATS CLI ==========")
    print(f"File   : {resume_path}")
    print(f"Format : {parsed['metadata'].get('format', '').upper()}")
    print(f"Role   : {scores.get('role_checked', args.role)}")
    print("--------------------------------------")
    print(f"Overall ATS Score : {scores['overall_score']} / 100\n")

    print("Section Scores:")
    for section, value in scores["section_scores"].items():
        print(f"  - {section.title():12}: {value:5.1f}")

    # Show keyword stats
    details = scores.get("details", {})
    print("\nKeyword Coverage:")
    print(f"  - Total keywords in profile : {details.get('total_keywords_checked', 0)}")
    print(f"  - Keywords found            : {details.get('keywords_found', 0)}")
    print(f"  - Keywords missing          : {details.get('keywords_missing', 0)}")

    missing = scores.get("missing_keywords", [])
    if missing:
        preview = ", ".join(missing[:15])
        if len(missing) > 15:
            preview += ", ..."
        print("\nMissing keywords (sample):")
        print(f"  {preview}")
    else:
        print("\nNo critical keywords missing for this profile.")

    print("======================================\n")


if __name__ == "__main__":
    run_cli()


# Resumate
**Your resume's best mate**

A production-grade, role-aware ATS (Applicant Tracking System) resume analyzer that helps job seekers optimize their resumes for specific roles using NLP, ML embeddings, and explainable scoring logic.

---

## Features

- **Smart Resume Parsing** - Extracts and structures resume content from PDF/DOCX
- **Role-Aware Analysis** - Analyzes resumes against **20+ job roles** across IT, Sales, Marketing, and more
- **Explainable ATS Scoring** - Transparent scoring with section-wise breakdowns
- **ML-Powered Insights** - Uses embeddings and similarity matching for keyword analysis
- **Actionable Feedback** - Missing keywords, bullet rewrite suggestions, and structural tips
- **Downloadable Reports** - Professional PDF feedback reports
- **Database-Backed** - Persistent storage for analytics and user history
- **Beautiful UI** - Clean, aesthetic, user-friendly interface

## Supported Roles

### IT - Development
Software Engineer, Frontend Developer, Backend Developer, Mobile Developer, Data Scientist, Machine Learning Engineer, Data Analyst

### IT - Infrastructure  
DevOps Engineer, Cloud Engineer, System Administrator, Database Administrator, Cybersecurity Analyst

### IT - Quality & Testing
QA Engineer

### Sales
Sales Representative, Sales Manager, Business Development

### Product & Management
Product Manager

### Marketing
Marketing Specialist

**Plus**: General ATS Check for universal compatibility

See [docs/ROLES.md](docs/ROLES.md) for complete list and details.

---

## Architecture

```
Resumate/
├── app/                    # Main Streamlit application
├── src/
│   ├── parsing/           # Resume parsing engine
│   ├── scoring/           # ATS scoring logic
│   ├── ml/                # ML/NLP components
│   ├── suggestions/       # Feedback generation
│   └── database/          # Database operations
├── data/
│   └── role_profiles/     # Role-specific ATS profiles
├── templates/             # PDF report templates
├── tests/                 # Unit tests
└── docs/                  # Documentation
```

---

## Quick Start

### Prerequisites

- Python 3.9+
- Supabase account (free tier)
- GCP account (for deployment)

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd "Role-Aware ATS Scorer"

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your Supabase credentials

# Run the app
streamlit run app/main.py
```

---

## Project Phases

- **Phase 1**: Project Foundation
- **Phase 2**: Resume Parsing Engine
- **Phase 3**: Role Profiles & Default ATS
- **Phase 4**: ATS Scoring Logic
- **Phase 5**: ML Layer (Similarity & NLP)
- **Phase 6**: Suggestion Engine
- **Phase 7**: Database Integration
- **Phase 8**: UI/UX Implementation
- **Phase 9**: Deployment on GCP
- **Phase 10**: Documentation & Polish

---

## Tech Stack

- **Frontend**: Streamlit + Custom CSS
- **Backend**: Python 3.9+
- **Database**: Supabase (PostgreSQL)
- **ML/NLP**: scikit-learn, sentence-transformers, spaCy
- **PDF Processing**: PyPDF2, python-docx
- **PDF Generation**: ReportLab, FPDF
- **Deployment**: GCP Cloud Run

---

## Database Schema

See `docs/database_schema.md` for detailed schema documentation.

---

## Design Philosophy

- **Pastel colors** (lavender, mint, soft beige)
- **Rounded cards** with soft shadows
- **Generous whitespace**
- **Friendly microcopy**
- **Kind, not judgmental** tone

---

## License

MIT License

---

## Author

Built for better resumes and brighter futures.

---

## Resume Bullet

> Built a comprehensive role-aware ATS resume analyzer supporting 20+ job roles across IT, Sales, and Marketing sectors. Uses NLP, embeddings, and explainable scoring logic with AI-driven feedback and a user-centric UI. Deployed on GCP with database-backed analytics.

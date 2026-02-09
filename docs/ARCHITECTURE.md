# Resumate Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      Streamlit UI Layer                      │
│                    (app/main.py)                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Landing    │  │  Processing  │  │   Results    │     │
│  │    Page      │  │    Screen    │  │  Dashboard   │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Processing Pipeline                      │
│                                                              │
│  ┌──────────────┐     ┌──────────────┐     ┌────────────┐ │
│  │   Resume     │────▶│    ATS       │────▶│  Suggestion│ │
│  │   Parser     │     │   Scorer     │     │  Generator │ │
│  └──────────────┘     └──────────────┘     └────────────┘ │
│         │                     │                    │        │
│         │                     │                    │        │
│         ▼                     ▼                    ▼        │
│  ┌──────────────┐     ┌──────────────┐     ┌────────────┐ │
│  │   PDF/DOCX   │     │   Role       │     │   ML       │ │
│  │   Extraction │     │   Profiles   │     │  Embeddings│ │
│  └──────────────┘     └──────────────┘     └────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Database Layer                           │
│                  (Supabase/PostgreSQL)                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │  users   │  │ resumes  │  │ats_results│  │downloads │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. **UI Layer** (`app/`)
- **Streamlit Application**: Main user interface
- **Custom CSS**: Pastel theme, rounded cards, beautiful styling
- **User Flow**: Upload → Process → Results → Download

### 2. **Parsing Module** (`src/parsing/`)
- **ResumeParser**: Extracts text from PDF/DOCX
- **Section Detection**: Identifies Skills, Experience, Education, Projects
- **Text Cleaning**: Normalizes and structures content

### 3. **Scoring Module** (`src/scoring/`)
- **ATSScorer**: Calculates ATS compatibility scores
- **Role Profiles**: Loads role-specific requirements
- **Section Scoring**: Skills, Experience, Education, Projects, Formatting
- **Keyword Matching**: Finds required vs. found keywords

### 4. **ML Module** (`src/ml/`)
- **EmbeddingMatcher**: Semantic similarity using sentence transformers
- **Keyword Matching**: Finds keywords even with variations
- **Similarity Scoring**: Cosine similarity between resume and role requirements

### 5. **Suggestions Module** (`src/suggestions/`)
- **SuggestionGenerator**: Creates actionable feedback
- **Bullet Improvements**: Suggests better bullet points
- **Structural Tips**: Recommends resume structure changes
- **Priority Actions**: Top 5 things to improve

### 6. **Database Module** (`src/database/`)
- **DatabaseClient**: Supabase operations
- **CRUD Operations**: Create, read, update, delete
- **User Management**: Anonymous and registered users
- **Analytics**: Track downloads and usage

### 7. **Data Layer** (`data/role_profiles/`)
- **Role Profiles**: JSON files with role-specific requirements
- **Default Profile**: General ATS check profile
- **Extensible**: Easy to add new roles

### 8. **Templates** (`templates/`)
- **PDF Generator**: Creates downloadable feedback reports
- **ReportLab**: Professional PDF formatting
- **Multi-page Reports**: Overview, scores, suggestions, actions

---

## Data Flow

```
1. User uploads resume (PDF/DOCX)
   ↓
2. ResumeParser extracts text and sections
   ↓
3. User selects role (optional)
   ↓
4. ATSScorer loads role profile
   ↓
5. Scoring happens:
   - Keyword matching
   - Section scoring
   - Formatting checks
   ↓
6. ML EmbeddingMatcher finds semantic matches
   ↓
7. SuggestionGenerator creates feedback
   ↓
8. Results saved to database
   ↓
9. UI displays results with visualizations
   ↓
10. User can download PDF feedback
```

---

## Technology Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Streamlit + Custom CSS |
| **Backend** | Python 3.9+ |
| **Database** | Supabase (PostgreSQL) |
| **ML/NLP** | sentence-transformers, scikit-learn, spaCy |
| **PDF Processing** | PyPDF2, python-docx |
| **PDF Generation** | ReportLab |
| **Deployment** | GCP Cloud Run |
| **Container** | Docker |

---

## Key Design Decisions

1. **Modular Architecture**: Each component is independent and testable
2. **Role-Aware**: Supports both role-specific and general ATS checks
3. **Explainable**: Scores come with explanations
4. **Database-Backed**: Persistent storage for analytics
5. **Beautiful UI**: User-centric design with pastel theme
6. **Production-Ready**: Scalable, maintainable, well-documented

---

## Future Enhancements

- [ ] LLM-powered bullet rewrites (OpenAI/Anthropic)
- [ ] Resume comparison (before/after)
- [ ] Multi-resume batch analysis
- [ ] Custom role profile creation
- [ ] Integration with job boards (LinkedIn, Indeed)
- [ ] Resume templates library
- [ ] A/B testing for resume versions

---

## Scalability Considerations

- **Database**: Supabase scales automatically
- **ML Models**: Can cache embeddings for performance
- **File Storage**: Consider cloud storage for large files
- **API Rate Limits**: Implement rate limiting for production
- **Caching**: Cache role profiles and embeddings

---

**Architecture designed for growth and maintainability!**

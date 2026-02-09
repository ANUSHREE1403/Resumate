# Resumate Project Roadmap

## Phase 1: Project Foundation (COMPLETED)

**Status**: **DONE**

**What's been set up:**
- Project structure and directories
- Configuration files (requirements.txt, .env.example, .gitignore)
- README with project vision
- Database schema documentation
- Initial Python modules (parsing, scoring, ML, suggestions, database)
- Role profiles JSON structure
- Basic Streamlit UI skeleton

**Next Steps**: Move to Phase 2

---

## Phase 2: Resume Parsing Engine (15%)

**Goal**: Extract and structure resume content from PDF/DOCX

**Tasks**:
- [ ] Test PDF parsing with sample resumes
- [ ] Test DOCX parsing with sample resumes
- [ ] Improve section identification (Skills, Experience, Education, Projects)
- [ ] Handle edge cases (scanned PDFs, complex formatting)
- [ ] Add text cleaning and normalization

**Files to work on**:
- `src/parsing/parser.py` - Enhance section detection
- `tests/test_parser.py` - Add comprehensive tests

**Success Criteria**:
- Can extract text from PDF and DOCX
- Can identify major sections (Skills, Experience, Education)
- Handles common resume formats

---

## Phase 3: Role Profiles & Default ATS (10%)

**Goal**: Create role-specific ATS profiles and default profile

**Tasks**:
- [ ] Add more role profiles (Software Engineer, Product Manager, etc.)
- [ ] Refine keyword lists for each role
- [ ] Create role profile loader
- [ ] Test role profile matching logic

**Files to work on**:
- `data/role_profiles/*.json` - Add more roles
- `src/scoring/scorer.py` - Enhance role profile loading

**Success Criteria**:
- 5+ role profiles available
- Default profile works for general checks
- Role profiles load correctly

---

## Phase 4: ATS Scoring Logic (20%)

**Goal**: Implement comprehensive ATS scoring algorithm

**Tasks**:
- [ ] Refine keyword matching algorithm
- [ ] Improve section scoring weights
- [ ] Add formatting checks (fonts, tables, headers)
- [ ] Implement score calculation with proper weights
- [ ] Add explainability (why each score)

**Files to work on**:
- `src/scoring/scorer.py` - Enhance scoring logic
- `tests/test_scorer.py` - Add scoring tests

**Success Criteria**:
- Scores are accurate and explainable
- Section scores make sense
- Overall score reflects resume quality

---

## Phase 5: ML Layer (Similarity & NLP) (15%)

**Goal**: Add ML-powered semantic matching

**Tasks**:
- [ ] Set up sentence-transformers model
- [ ] Implement embedding-based similarity
- [ ] Add semantic keyword matching
- [ ] Integrate ML scores into overall scoring
- [ ] Optimize model loading and caching

**Files to work on**:
- `src/ml/embeddings.py` - Enhance embedding matching
- Integrate with `src/scoring/scorer.py`

**Success Criteria**:
- Semantic similarity works
- Finds keywords even with variations
- Improves overall scoring accuracy

---

## Phase 6: Suggestion Engine (10%)

**Goal**: Generate actionable feedback

**Tasks**:
- [ ] Enhance bullet point suggestions
- [ ] Add structural improvement tips
- [ ] Create priority action list
- [ ] Optional: Add LLM-powered rewrites (OpenAI/Anthropic)

**Files to work on**:
- `src/suggestions/generator.py` - Enhance suggestions
- Optional: Add LLM integration

**Success Criteria**:
- Suggestions are actionable
- Users understand what to improve
- Priority actions are clear

---

## Phase 7: Database Integration (10%)

**Goal**: Connect to Supabase and store results

**Tasks**:
- [ ] Set up Supabase project
- [ ] Run database schema SQL
- [ ] Test database operations
- [ ] Add error handling
- [ ] Implement user session management

**Files to work on**:
- `src/database/db_client.py` - Test and refine
- Set up Supabase project

**Success Criteria**:
- Can save resumes and results
- Can retrieve user history
- Database operations are reliable

---

## Phase 8: UI/UX Implementation (10%)

**Goal**: Beautiful, user-friendly interface

**Tasks**:
- [ ] Enhance Streamlit UI with custom CSS
- [ ] Add progress animations
- [ ] Create results dashboard
- [ ] Add score visualization (circular meters, charts)
- [ ] Implement suggestion cards
- [ ] Add download feedback button

**Files to work on**:
- `app/main.py` - Complete UI implementation
- `app/styles.css` - Custom styles (if needed)

**Success Criteria**:
- UI is beautiful and intuitive
- Results are easy to understand
- Feedback is actionable

---

## Phase 9: Deployment on GCP (5%)

**Goal**: Deploy to GCP Cloud Run

**Tasks**:
- [ ] Create Dockerfile
- [ ] Set up Cloud Run configuration
- [ ] Configure environment variables
- [ ] Test deployment
- [ ] Set up custom domain (optional)

**Files to work on**:
- `Dockerfile` - Create container
- `cloudbuild.yaml` - CI/CD (optional)

**Success Criteria**:
- App runs on Cloud Run
- Free tier limits respected
- App is accessible publicly

---

## Phase 10: Documentation & Polish (5%)

**Goal**: Make it interview-ready

**Tasks**:
- [ ] Complete README with screenshots
- [ ] Add architecture diagram
- [ ] Write resume bullet point
- [ ] Add demo video (optional)
- [ ] Polish code comments

**Success Criteria**:
- README is comprehensive
- Code is well-documented
- Ready to show in interviews

---

## Current Focus

**Start with Phase 2**: Resume Parsing Engine

Test the current parser with a sample resume and iterate from there!

---

## Progress Tracking

- Phase 1: 100%
- Phase 2: 0%
- Phase 3: 0%
- Phase 4: 0%
- Phase 5: 0%
- Phase 6: 0%
- Phase 7: 0%
- Phase 8: 0%
- Phase 9: 0%
- Phase 10: 0%

**Overall Progress**: 10% (Phase 1 complete!)

# Resumate Database Schema

## Overview

Resumate uses **Supabase (PostgreSQL)** for persistent storage. This schema supports user analytics, resume history, and feedback downloads.

---

## Tables

### 1. `users`

Stores user information (supports anonymous users).

```sql
CREATE TABLE users (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE,
    created_at TIMESTAMP DEFAULT NOW(),
    last_active_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);
```

**Fields:**
- `user_id`: Unique identifier (UUID)
- `email`: Optional email (for returning users)
- `created_at`: Account creation timestamp
- `last_active_at`: Last activity timestamp

---

### 2. `resumes`

Stores uploaded resume data.

```sql
CREATE TABLE resumes (
    resume_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,
    resume_text TEXT NOT NULL,
    file_name VARCHAR(255),
    file_type VARCHAR(10), -- 'pdf' or 'docx'
    upload_time TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_resumes_user_id ON resumes(user_id);
CREATE INDEX idx_resumes_upload_time ON resumes(upload_time);
```

**Fields:**
- `resume_id`: Unique identifier
- `user_id`: Foreign key to users table
- `resume_text`: Extracted text content
- `file_name`: Original filename
- `file_type`: File format
- `upload_time`: Upload timestamp

---

### 3. `ats_results`

Stores ATS analysis results.

```sql
CREATE TABLE ats_results (
    result_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    resume_id UUID REFERENCES resumes(resume_id) ON DELETE CASCADE,
    role_selected VARCHAR(255), -- NULL for general ATS check
    ats_score DECIMAL(5,2) NOT NULL CHECK (ats_score >= 0 AND ats_score <= 100),
    section_scores JSONB NOT NULL, -- {"skills": 22, "experience": 35, ...}
    missing_keywords JSONB, -- ["keyword1", "keyword2", ...]
    found_keywords JSONB, -- ["keyword1", "keyword2", ...]
    suggestions JSONB, -- {"bullets": [...], "structure": [...]}
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_ats_results_resume_id ON ats_results(resume_id);
CREATE INDEX idx_ats_results_role ON ats_results(role_selected);
CREATE INDEX idx_ats_results_score ON ats_results(ats_score);
CREATE INDEX idx_ats_results_created_at ON ats_results(created_at);
```

**Fields:**
- `result_id`: Unique identifier
- `resume_id`: Foreign key to resumes table
- `role_selected`: Job role name (NULL for general analysis)
- `ats_score`: Overall ATS score (0-100)
- `section_scores`: JSON object with section-wise scores
- `missing_keywords`: Array of missing keywords
- `found_keywords`: Array of found keywords
- `suggestions`: JSON object with improvement suggestions
- `created_at`: Analysis timestamp

---

### 4. `feedback_downloads`

Tracks PDF feedback downloads.

```sql
CREATE TABLE feedback_downloads (
    download_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    result_id UUID REFERENCES ats_results(result_id) ON DELETE CASCADE,
    download_type VARCHAR(10) DEFAULT 'pdf',
    timestamp TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_feedback_downloads_result_id ON feedback_downloads(result_id);
CREATE INDEX idx_feedback_downloads_timestamp ON feedback_downloads(timestamp);
```

**Fields:**
- `download_id`: Unique identifier
- `result_id`: Foreign key to ats_results table
- `download_type`: Type of download (currently 'pdf')
- `timestamp`: Download timestamp

---

## Supabase Setup Instructions

1. **Create a Supabase project** at [supabase.com](https://supabase.com)

2. **Run the SQL schema** in Supabase SQL Editor:
   - Copy the SQL from each table above
   - Execute in order (users → resumes → ats_results → feedback_downloads)

3. **Get your credentials**:
   - Go to Project Settings → API
   - Copy `Project URL` → `SUPABASE_URL`
   - Copy `anon public` key → `SUPABASE_KEY`
   - Copy `service_role` key → `SUPABASE_SERVICE_KEY` (keep secret!)

4. **Add to `.env` file**:
   ```
   SUPABASE_URL=https://xxxxx.supabase.co
   SUPABASE_KEY=eyJhbGc...
   SUPABASE_SERVICE_KEY=eyJhbGc...
   ```

---

## Example Queries

### Get user's analysis history
```sql
SELECT 
    r.upload_time,
    ar.role_selected,
    ar.ats_score,
    ar.created_at
FROM ats_results ar
JOIN resumes r ON ar.resume_id = r.resume_id
WHERE r.user_id = 'user-uuid-here'
ORDER BY ar.created_at DESC;
```

### Get average ATS score by role
```sql
SELECT 
    role_selected,
    AVG(ats_score) as avg_score,
    COUNT(*) as count
FROM ats_results
WHERE role_selected IS NOT NULL
GROUP BY role_selected
ORDER BY avg_score DESC;
```

---

## Notes

- All timestamps use `TIMESTAMP` (timezone-aware)
- JSONB fields allow efficient querying and indexing
- Foreign keys ensure data integrity
- Indexes optimize common queries

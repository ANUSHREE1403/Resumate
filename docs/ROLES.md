# Available Role Profiles

Resumate supports **20+ role profiles** across multiple industries and sectors.

---

## General

- **General ATS Check** - Universal ATS compatibility check without role-specific requirements

---

## IT - Development

- **Software Engineer** - Full-stack development, algorithms, software engineering
- **Frontend Developer** - HTML, CSS, JavaScript, React, Vue, Angular
- **Backend Developer** - Server-side development, APIs, databases, microservices
- **Mobile Developer** - iOS/Android development, React Native, Flutter
- **Data Scientist** - Machine learning, statistics, data analysis, Python
- **Machine Learning Engineer** - ML models, MLOps, model deployment, TensorFlow/PyTorch
- **Data Analyst** - Data analysis, SQL, Excel, Tableau, Power BI, reporting

---

## IT - Infrastructure

- **DevOps Engineer** - CI/CD, Docker, Kubernetes, cloud platforms, automation
- **Cloud Engineer** - AWS, Azure, GCP, cloud architecture, migration
- **System Administrator** - Linux/Windows server management, network administration
- **Database Administrator** - SQL, database design, performance tuning, backup/recovery
- **Cybersecurity Analyst** - Network security, vulnerability assessment, incident response

---

## IT - Quality & Testing

- **QA Engineer** - Test automation, manual testing, Selenium, test planning

---

## Sales

- **Sales Representative** - CRM, lead generation, negotiation, quota management
- **Sales Manager** - Team leadership, sales strategy, revenue growth, performance management
- **Business Development** - Lead generation, partnerships, market research, BDR/SDR

---

## Product & Management

- **Product Manager** - Product strategy, roadmap, agile/scrum, stakeholder management

---

## Marketing

- **Marketing Specialist** - Digital marketing, SEO/SEM, social media, content marketing, analytics

---

## Adding New Roles

To add a new role profile:

1. Create a JSON file in `data/role_profiles/` with the format:
   ```json
   {
     "role_name": "Role Name",
     "description": "Description",
     "required_skills": ["Skill1", "Skill2"],
     "required_keywords": ["keyword1", "keyword2"],
     "section_weights": {
       "skills": 0.25,
       "experience": 0.35,
       "education": 0.15,
       "projects": 0.15,
       "formatting": 0.15
     }
   }
   ```

2. Add the role to the appropriate category in `src/scoring/role_loader.py`

3. The role will automatically appear in the UI dropdown!

---

## Role Profile Structure

Each role profile includes:

- **required_skills**: High-level skills expected
- **required_keywords**: Specific keywords/phrases ATS systems look for
- **section_weights**: How much each section matters for scoring
- **preferred_qualifications**: Nice-to-have qualifications

---

**Total Roles Available**: 20+ profiles covering major IT and Sales positions!

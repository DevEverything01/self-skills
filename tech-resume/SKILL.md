---
name: tech-resume
description: "Use this skill whenever a user wants to create, review, improve, or polish a technical resume or CV, especially for software engineering, CS, or related tech roles. Triggers include: any mention of '简历', 'resume', 'CV', '校招', '实习', 'internship', 'campus recruitment', '春招', '秋招', or requests to write/review/improve a resume for tech positions. Also trigger when the user provides project descriptions, work experience, or skills and wants them formatted into a resume, or when they ask for resume advice specific to software/tech roles. Covers both Chinese (国内互联网校招/社招) and international tech job markets. If the user asks to produce the resume as a file, combine this skill with the docx or pdf skill for output."
---

# Tech Resume Skill

Create professional, ATS-friendly technical resumes optimized for software engineering internships, campus recruitment, and junior developer positions.

## Core Principles

1. **One page only** — Recruiters spend 15-30 seconds per resume. Every line must earn its place.
2. **Quantify everything** — "Improved API response time by 40%" beats "optimized backend performance."
3. **Tailor to the role** — Emphasize skills and projects that match the target position's JD.
4. **Show, don't tell** — Replace subjective claims ("strong learner") with evidence ("LeetCode 300+ solved, contest rating 1800+").
5. **Tech-specific language** — Use precise technical terms: "Gin framework" not "a Go web framework."

## Resume Structure

Use this section order. Each section has specific rules below.

### 1. Header (基本信息)
- Name (large, bold), phone, email, GitHub/blog link
- For Chinese campus recruitment: add university, expected graduation date, and political status (党员/团员) only if required
- Do NOT include: photo, age, gender, marital status (unless culturally expected and user requests it)
- GitHub and personal blog links are strong signals — always include if available

### 2. Education (教育背景)
- School name, degree, major, graduation date (expected)
- GPA — include if ≥ 3.0/4.0 or ≥ 80/100; omit if low, never lie
- Relevant coursework — only list 4-6 courses that align with the target role
- Awards, scholarships — brief, one line

### 3. Skills (技术栈)
Format as categorized one-liners:
```
Languages: Go, Java, Python, JavaScript/TypeScript
Frameworks: Gin, Spring Boot, React, Next.js
Databases: MySQL, Redis, MongoDB
Tools: Git, Docker, Linux, CI/CD (GitHub Actions)
```
Rules:
- Only list technologies you can discuss in an interview
- Order by proficiency (strongest first)
- Avoid proficiency ratings (★★★☆☆ or "熟练/了解") — they're subjective and waste space
- Group logically: languages → frameworks → databases → infrastructure/tools

### 4. Experience (实习/工作经历)
If the user has internship experience, place this before projects. Format:

```
**Company Name** | Role | Date Range
- [Action verb] + [what you did] + [with what tech] + [achieving what result]
- Designed and implemented a distributed task scheduler using Go and Redis, reducing job latency by 35%
- Built RESTful APIs serving 10K+ QPS with Gin framework, integrated JWT auth and rate limiting
```

Rules:
- 3-5 bullet points per role
- Every bullet starts with a strong action verb: 设计/实现/优化/搭建/重构 (Designed/Implemented/Optimized/Built/Refactored)
- Avoid: 参与/协助/负责 (Participated/Assisted/Responsible for) — these are weak
- Quantify when possible: QPS, latency reduction %, lines of code, user count

### 5. Projects (项目经历)
The most important section for students without internship experience. Format:

```
**Project Name** — One-line description | Tech Stack | [GitHub link]
- What the project does (1 sentence, user-facing value)
- Your specific contribution (3-4 bullets using action verbs)
- Technical highlights (architecture decisions, performance numbers)
```

Rules:
- 2-3 projects maximum; depth over breadth
- Prioritize projects that demonstrate: system design thinking, real users/deployment, non-trivial technical challenges
- Personal projects > course assignments (shows initiative)
- Include GitHub links for open-source projects
- Each bullet should pass the "so what?" test — if removing it loses no information, cut it

### 6. Other (optional sections)
- **Competitions/Awards**: ACM, LeetCode contests, hackathons, mathematical modeling — great differentiators
- **Open Source Contributions**: Even small PRs to well-known projects are valuable
- **Certifications**: Cloud certs (AWS/GCP), language certs (only if relevant)
- **Self-evaluation**: Skip it entirely unless you have something truly concrete ("Published 2 papers in CVPR", "Maintained an OSS project with 500+ stars")

## Writing the Bullet Points

Use the **XYZ Formula**: Accomplished [X] as measured by [Y], by doing [Z].

### Strong examples:
- "Implemented a real-time collaborative editing module using WebSocket and CRDT, supporting 50+ concurrent users with <100ms sync latency"
- "Designed a multi-stage CI/CD pipeline with GitHub Actions, reducing deployment time from 30min to 5min"
- "Built an AI-powered mock interview platform using Vercel AI SDK with streaming responses, serving 200+ campus users"

### Weak examples (avoid these):
- "Responsible for backend development" → What did you actually build?
- "Participated in the project" → What was YOUR contribution?
- "Used React to build frontend" → Every React dev does this. What was special?
- "Familiar with data structures and algorithms" → Prove it with contest results or project complexity

## Formatting Rules

- Font: Use a clean sans-serif (Noto Sans SC for Chinese, Inter/Helvetica for English)
- Margins: 0.5-0.7 inch / 1.2-1.8 cm
- Font size: Name 16-18pt, section headers 12-14pt, body 10-11pt
- Consistent date format throughout (e.g., 2024.06 - 2025.03)
- Use em-dash (—) or pipe (|) as separators, not slashes
- Bold project/company names, not the descriptions
- No colors, icons, or fancy templates — keep it monochrome and clean
- PDF output preferred (preserves formatting across systems)

## Chinese Campus Recruitment Specifics (国内校招特别说明)

For 国内校招/春招/秋招:
- Title the resume with your name, not "个人简历"
- Expected graduation date is critical — always include it
- 985/211 status matters; if your school isn't in those tiers (双非), compensate with strong projects, competitions, and internship experience
- For 双非 students: lead with your strongest projects or internship, not education
- Political status (党员) is sometimes required on application forms but optional on resumes
- "意向岗位" (target position) at the top helps HR route your resume quickly
- Include "求职意向：后端开发工程师（实习）" style line if applying through campus portals

## Workflow

When a user asks for resume help:

1. **Gather information**: Ask what role they're targeting, what projects/experience they have, and what tech stack they use. Check memory for existing context first.
2. **Draft**: Write the resume content following the structure above.
3. **Review pass**: Check every bullet against the XYZ formula. Cut anything vague.
4. **Format**: If the user wants a file, use the docx or pdf skill to produce a professionally formatted document.
5. **Iterate**: Present the draft and ask for feedback. Common revisions: reordering sections, expanding/condensing projects, adjusting for a specific company's JD.

## Reference

For detailed templates, example resumes, and action verb lists, see `references/templates.md`.

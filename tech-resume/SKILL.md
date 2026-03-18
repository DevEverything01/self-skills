---
name: tech-resume
description: "Use this skill whenever a user wants to create, review, improve, or polish a technical resume or CV, especially for software engineering, CS, or related tech roles. Triggers include: any mention of '简历', 'resume', 'CV', '校招', '实习', 'internship', 'campus recruitment', '春招', '秋招', or requests to write/review/improve a resume for tech positions. Also trigger when the user provides project descriptions, work experience, or skills and wants them formatted into a resume, or when they ask for resume advice specific to software/tech roles. Covers both Chinese (国内互联网校招/社招) and international tech job markets, all seniority levels from intern to staff+. If the user asks to produce the resume as a file, combine this skill with the docx or pdf skill for output. Also trigger when users ask about LinkedIn optimization, how to tailor a resume for a specific job posting, or want help translating a Chinese resume to English (or vice versa)."
---

# Tech Resume Skill

Create professional, ATS-friendly technical resumes for software engineering and related tech roles — from intern to staff-level, for both Chinese and international markets.

## Language Adaptation

Match the user's language. If they write in Chinese, respond in Chinese and produce a Chinese resume. If they write in English, respond in English and produce an English resume. If they provide a JD in one language but converse in another, ask which language they want the resume in.

## Core Philosophy

The person reading your resume — whether a recruiter doing a first pass, a hiring manager squinting at a screen between meetings, or an AI system parsing structured fields — will spend very little time on it. Maybe 30 seconds for a human, maybe less. Everything in the resume should earn its place.

This means:

**Ruthless prioritization.** There's no mandatory template. Any section that showcases a genuine strength belongs; anything that doesn't should go. A student with amazing open-source contributions but mediocre GPA should lead with projects, not education. A senior engineer with a decade of impact should not waste space listing coursework.

**Evidence over assertion.** "Improved API latency by 40%" is useful information. "Strong problem-solving skills" is not — it's a claim anyone can make. Every bullet should pass the "so what?" test: if removing it loses no concrete information, cut it.

**Write for both humans and machines.** Many companies use ATS or AI systems to extract structured data from resumes before a human ever sees them. This means: use standard section headings, keep text selectable (not image-only), spell out acronyms on first use, and avoid complex multi-column layouts that confuse parsers. At the same time, use visual hierarchy — bold key metrics, put the most impressive content first — so a human scanning quickly catches your highlights.

**Quantify relentlessly.** Numbers are the fastest way to communicate impact. QPS, latency percentiles, user counts, coverage percentages, time saved — whatever is measurable and meaningful. Even rough estimates ("serving ~10K users") beat vague claims ("large user base").

**Tailor to the role.** A generic resume is a missed opportunity. When a JD is available, mirror its language and emphasize matching experience. When it's not, optimize for the most common requirements of the target role type.

## Resume Structure

The sections below are a recommended framework, not a rigid template. Reorder based on what's strongest — the goal is to put the most compelling content where it gets seen first.

### Header
- Name (prominent), phone, email, GitHub/portfolio link
- For Chinese campus recruitment: university, expected graduation, target position (求职意向)
- For international: location (city) is common; no photo, age, gender, or marital status
- GitHub and personal blog/portfolio links are strong signals for tech roles — always include if available
- Omit: photo (unless culturally expected and requested), ID numbers, home address, birthday

### Education
- University, degree, major, graduation date
- GPA: include if it helps (≥3.0/4.0, ≥80/100, or top N%); omit if it hurts — never fabricate
- Relevant coursework: 4-6 courses max, only those that align with target role
- Awards/scholarships: one line, brief
- For senior engineers (5+ years): education can be minimal — school, degree, year. Nobody cares about your coursework at that point.

### Skills / Tech Stack
Categorized one-liners work best:
```
Languages: Go, Java, Python, TypeScript
Frameworks: Gin, Spring Boot, React, Next.js
Infrastructure: MySQL, Redis, Docker, Kubernetes, GitHub Actions
```
- Only list what you can discuss confidently in an interview
- Order by proficiency within each category
- Avoid subjective ratings (★★★☆ or "熟练/了解") — they waste space and mean different things to different people
- For senior roles, this section can be shorter — your experience section already demonstrates your stack

### Experience
For anyone with professional experience (internships count), this is typically the strongest section.

Format:
```
**Company Name** | Role Title | Start – End
- [Action verb] + [what you built/did] + [with what tech] + [achieving what measurable result]
```

Writing strong bullets:
- Start every bullet with a strong action verb: Designed, Implemented, Optimized, Built, Refactored, Migrated, Led (设计、实现、优化、搭建、重构、迁移、主导)
- Avoid weak verbs: Participated, Assisted, Responsible for (参与、协助、负责) — these describe job descriptions, not achievements
- Use the XYZ formula: Accomplished [X] as measured by [Y], by doing [Z]
- 3-5 bullets per role; each one should convey distinct value
- Most impactful bullet first within each role

For senior/staff roles, also consider:
- Scope indicators: team size led, number of services owned, org-wide impact
- Technical leadership: design docs authored, architecture decisions, mentorship
- Business impact: revenue influenced, cost reduction, customer-facing metrics

### Projects
The most important section for those without (or with limited) professional experience.

Format:
```
**Project Name** — One-line description | Tech Stack | [GitHub link]
- What it does (user-facing value, one sentence)
- Your specific contributions (3-4 bullets with action verbs)
- Technical highlights (architecture choices, performance numbers)
```

- 2-3 projects max — depth over breadth
- Prioritize: real users/deployment > system design complexity > course assignments
- Personal/open-source projects show initiative
- Include GitHub links when possible
- Each bullet must pass the "so what?" test

### Optional Sections
Include any of these if they strengthen your candidacy:

- **Competitions/Awards**: ACM-ICPC, LeetCode contests, hackathons, math modeling — strong differentiators especially for students
- **Open Source**: Even small PRs to well-known projects demonstrate real-world collaboration
- **Publications**: Conference papers, especially at top venues (CVPR, NeurIPS, SIGMOD, etc.)
- **Certifications**: Cloud certs (AWS/GCP), only if relevant to the target role
- **Speaking/Writing**: Tech talks, popular blog posts, conference presentations

Skip: generic self-evaluations ("热爱编程"、"team player"), hobbies (unless remarkably relevant), references ("available upon request").

## Formatting & Layout

### Visual Hierarchy
The goal: someone scanning for 30 seconds should immediately catch your strongest points.
- **Bold key metrics and outcomes** within bullet points (e.g., **P99 latency reduced 70%**, **500K DAU**)
- Company/project names are bold by default
- Clear section separators (bold headers + whitespace or horizontal rules)
- Most important information first within each section

### Typography
- Font: clean sans-serif — Noto Sans SC for Chinese content, Inter/Calibri/Helvetica for English
- Margins: 0.5–0.7 inch (1.2–1.8 cm)
- Font size: name 16–18pt, section headers 12–14pt, body 10–11pt
- Consistent date format throughout (e.g., 2024.06 – 2025.03 or Jun 2024 – Mar 2025)
- Em-dash (—) or pipe (|) as separators, not slashes
- Color: monochrome + at most one accent color. Restraint is professionalism.

### ATS / AI Friendliness
- Standard section titles: "Education", "Experience", "Skills" (or their standard Chinese equivalents: "教育背景", "工作/实习经历", "技术栈")
- All text must be selectable (not image-only)
- First occurrence of acronyms should be spelled out: "Continuous Integration/Continuous Deployment (CI/CD)"
- Avoid complex multi-column layouts — AI parsers may scramble them
- PDF is the preferred output format (preserves formatting across systems)

### File Naming
The filename is the first thing a recruiter sees. Format: **Name-School/Company-TargetRole**
- Chinese: `张三-XX大学-后端开发实习.pdf`
- English: `San_Zhang_Backend_Engineer.pdf`
- If you have a standout credential that fits in a few words, add it: `张三-XX大学-后端开发-字节实习.pdf`

### Page Length
- Students/new grads/early career (< 3 years): strictly one page
- Mid-career (3-8 years): one page preferred, two pages acceptable if the content justifies it
- Senior/staff+ (8+ years): two pages is fine; still aim for density over padding

## Market-Specific Guidance

### Chinese Campus Recruitment (校招/春招/秋招)
- Expected graduation date is critical — always include
- "求职意向" (target position) at the top helps HR route quickly
- 985/211 status matters in initial screening. For 双非 students: compensate by leading with strong projects, competitions, or internship experience — put your most impressive content first so the reviewer is hooked before noticing the school name
- Political status (党员/团员): sometimes required on application forms, optional on resumes
- Application channels matter: 内推 > 官网直投 > 招聘平台. Internal referrals can bypass screening biases
- Many large companies (字节、阿里、腾讯 etc.) use AI keyword matching in early screening — make sure JD keywords appear naturally in your descriptions
- Title the resume with your name, not "个人简历"

### Chinese Social Recruitment (社招)
- Lead with experience, not education
- Emphasize progression: increasing scope, team size, impact across roles
- Company reputation helps but results matter more — quantify everything
- Include tech leadership signals: design reviews, mentoring, architecture decisions

### North America / International
- No photo, age, gender, date of birth, or marital status — ever
- Location: city and state/country only (no street address)
- Education goes at the bottom for experienced candidates
- "References available upon request" is unnecessary — everyone knows this
- For non-native English speakers: have the resume proofread for natural phrasing
- Visa/work authorization: mention only if it's a strength ("US Citizen" or "Permanent Resident"); omit if it might cause early rejection — discuss in interviews instead

## Workflow

### When creating a resume from scratch

1. **Gather context**: Ask for target role/company, current experience level, tech stack, key projects, and any specific achievements. Check if the user has a JD to optimize against. If the user provides a JD, extract its key requirements and keywords.

2. **Choose structure**: Based on the user's strengths, decide section order. Students without internships: Education → Skills → Projects → Optional. Experienced engineers: Header → Experience → Projects/Skills → Education. Adjust freely.

3. **Draft content**: Write all sections following the principles above. For each bullet point, verify it starts with a strong verb, contains specifics, and ideally includes a number.

4. **Review pass**: Read through the draft as if you're a recruiter scanning for 30 seconds. Check:
   - Does the most impressive content jump out immediately?
   - Does every bullet pass the "so what?" test?
   - Are weak verbs eliminated?
   - Are metrics bolded for visual scanning?
   - Is the page length appropriate for the experience level?

5. **Output as PDF**: Always produce the final resume as a styled PDF using the bundled `scripts/generate_resume_pdf.py` script. Structure the resume content as JSON, run the script to generate the PDF, and deliver it to the user. See the "PDF Output" section below for details.

### When reviewing/improving an existing resume

1. **Read carefully**: Understand what the user currently has.

2. **Diagnose issues**: Common problems include weak verbs, missing quantification, poor ordering (burying strong content), irrelevant sections taking up space, inconsistent formatting, and missing keywords for target roles.

3. **Prioritize feedback**: Start with high-impact changes (content and structure), then address formatting. Don't overwhelm with 20 issues at once — group them logically.

4. **Rewrite, don't just comment**: Instead of saying "this bullet is weak," show the improved version. Before/after comparisons are the most effective form of feedback.

5. **Iterate**: Present the revised version and ask what the user thinks. Common follow-ups: reordering sections, expanding/condensing specific projects, tailoring for a different role.

### When tailoring to a specific JD

1. **Extract key requirements** from the JD: required skills, nice-to-haves, responsibility keywords, team/product context.

2. **Map user's experience** to JD requirements. Identify direct matches, transferable experience, and gaps.

3. **Rewrite bullets** to naturally incorporate JD keywords while maintaining honesty. Don't fabricate experience — instead, emphasize the most relevant aspects of real experience.

4. **Reorder sections/bullets** so the most JD-relevant content appears first.

## PDF Output (Default)

The resume should always be delivered as a **professionally styled PDF** — not just markdown text. This skill bundles a PDF generation script at `scripts/generate_resume_pdf.py` that handles typography, layout, and visual design automatically.

### How It Works

1. **Write the resume content as a JSON data file** following the schema in the script (see bottom of `scripts/generate_resume_pdf.py` for the full schema). The JSON structure mirrors the resume sections: header, skills, experience, projects, education, other.

2. **Run the script** to generate the PDF:
   ```bash
   pip install weasyprint --break-system-packages -q
   python <skill-path>/scripts/generate_resume_pdf.py resume_data.json output.pdf --theme modern
   ```

3. **Three color themes** are available:
   - `modern` (default): Professional blue headers + blue accent lines. Clean and confident. Best for most use cases.
   - `minimal`: Monochrome dark blue-grey. Understated and elegant. Good for conservative industries or senior roles.
   - `bold`: Deep navy headers + red accent color. Eye-catching. Good for startups or creative tech roles.

### Design Principles Built Into the Script

- **Metric highlighting**: Wrap key numbers in `**double asterisks**` in bullet text and they'll automatically render in a colored bold that pops visually (e.g., `"P99延迟从200ms降至**60ms**"` → the "60ms" appears in bold accent color)
- **Visual hierarchy**: Name is large (20pt), section headers are medium (12pt) with colored underlines, body text is comfortable (9.5pt)
- **ATS-friendly**: All text is selectable, standard fonts, no multi-column layout that confuses parsers
- **CJK support**: Uses system CJK fonts (Droid Sans Fallback) via weasyprint — Chinese, Japanese, Korean text renders correctly alongside Latin text
- **Bullet styling**: Bullets use the accent color for the dot, creating subtle visual rhythm
- **Date alignment**: Dates are right-aligned on the same line as company/school names
- **A4 page size** with 15mm margins — standard for both Chinese and international markets

### JSON Data Schema

The JSON structure has two parts: `header` and `sections`. Sections are rendered in array order, so put the most important sections first.

```json
{
  "header": {
    "name": "张三",
    "target_position": "后端开发工程师（实习）",
    "phone": "138-xxxx-xxxx",
    "email": "zhangsan@email.com",
    "github": "github.com/zhangsan",
    "blog": "zhangsan.dev",
    "linkedin": "linkedin.com/in/zhangsan",
    "location": "San Francisco, CA"
  },
  "sections": [
    {"type": "skills", "title": "技术栈", "items": [{"category": "语言", "values": "Go, Java"}]},
    {"type": "experience", "title": "实习经历", "items": [{"company": "...", "role": "...", "dates": "...", "tech": "", "bullets": ["..."]}]},
    {"type": "projects", "title": "项目经历", "items": [{"name": "...", "description": "...", "tech": "...", "link": "...", "bullets": ["..."]}]},
    {"type": "education", "title": "教育背景", "items": [{"school": "...", "degree": "...", "dates": "...", "details": ["..."]}]},
    {"type": "summary", "title": "个人简介", "items": ["paragraph text..."]},
    {"type": "other", "title": "其他", "items": ["bullet text with **highlighted metrics**"]}
  ]
}
```

All fields in `header` except `name` are optional. Section order in the array determines display order. Use `**double asterisks**` around key metrics in bullet text to highlight them.

### File Naming

Name the output PDF following the convention: **Name-School/Company-TargetRole.pdf**
- Chinese: `张三-XX大学-后端开发实习.pdf`
- English: `San_Zhang_Backend_Engineer.pdf`

## Reference

For templates, action verb lists, common mistakes checklist, and per-role keyword guides, see `references/templates.md`.

---
name: tech-resume
description: "Use this skill whenever a user wants to create, review, improve, or polish a technical resume or CV, especially for software engineering, CS, or related tech roles. Triggers include: any mention of '简历', 'resume', 'CV', '校招', '实习', 'internship', 'campus recruitment', '春招', '秋招', or requests to write/review/improve a resume for tech positions. Also trigger when the user provides project descriptions, work experience, or skills and wants them formatted into a resume, or when they ask for resume advice specific to software/tech roles. Covers both Chinese (国内互联网校招/社招) and international tech job markets. If the user asks to produce the resume as a file, combine this skill with the docx or pdf skill for output."
---

# Tech Resume Skill

Create professional, ATS-friendly technical resumes optimized for software engineering internships, campus recruitment, and junior developer positions.

## Core Principles

1. **One page only** — 筛简历的人每份只花几分钟甚至不到一分钟，三四页简历外加大量业务和技术细节，读起来真的很痛苦。一页纸，每一行都要值得留下。
2. **30 秒扫描测试** — 站在读简历的人的角度思考：如果他只有 30 秒看你的简历，你希望通过什么方式让他立刻看到你最大的亮点？通过加粗、合理的视觉层次和排版设计来引导视线。
3. **没有"规定"模板** — 简历没有任何硬性规定什么必须放、什么不能放。任何你觉得是亮点的都可以放，觉得价值不高的就大胆删掉。下面的结构只是推荐框架，按你的实际情况灵活调整。
4. **同时为人和 AI 而写** — 很多公司会用 AI 抽取简历的结构化信息再做初筛，所以简历需要对人类可读性好（视觉层次清晰）的同时对机器也友好（文本结构规整、关键词明确、避免纯图片简历）。
5. **Quantify everything** — "Improved API response time by 40%" beats "optimized backend performance."
6. **Tailor to the role** — Emphasize skills and projects that match the target position's JD.
7. **Show, don't tell** — Replace subjective claims ("strong learner") with evidence ("LeetCode 300+ solved, contest rating 1800+").
8. **Tech-specific language** — Use precise technical terms: "Gin framework" not "a Go web framework."

## Resume Structure

以下是推荐的 section 顺序，但记住：简历没有固定"规定"。根据你自己的情况灵活调整——如果项目经历远强于教育背景，就把项目放前面；如果有突出的竞赛成绩，单独拉一个 section 放到显眼位置。核心原则是**把你最强的亮点放在最容易被看到的地方**。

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

### File Naming (非常重要)
简历 PDF 的文件名是 HR 最先看到的东西。命名格式：**姓名-学校/公司-投递岗位**，例如 `张三-XX大学-后端开发实习.pdf`。如果有突出亮点且能用几个字说清楚，可以加上，例如 `张三-XX大学-后端开发-字节实习经历.pdf`。这样 HR 看着舒服，想回头找你的简历也能非常快地找到。

### Visual Hierarchy (视觉引导)
核心目标：让 30 秒扫一眼的人立刻抓住你最大的亮点。
- **加粗关键数据和成果**：项目名、公司名加粗是基本操作，更重要的是在 bullet point 中对关键成果数字加粗（如 **P99 延迟降低 70%**、**日活 50 万**），让扫读者一眼就能被数字吸引
- Section 标题用明显的分隔（加粗 + 横线或留白），形成清晰的阅读节奏
- 最重要的信息放在每个 section 的第一条

### ATS / AI 解析友好
很多公司已经在用 AI 对简历做结构化抽取后供 HR 和用人经理筛选，所以：
- 使用标准的 section 标题（"教育背景"、"项目经历"、"技术栈"），不要用花哨的自定义标题
- 文字内容必须是可选中复制的文本，不要用纯图片简历
- 关键技术词直接写全称，不要只用缩写（第一次出现写 "Continuous Integration/Continuous Deployment (CI/CD)"，后续可以缩写）
- 保持简洁的排版结构（标题-内容的层级关系清晰），避免多栏复杂布局，因为 AI 解析器可能会把多栏内容混在一起

### Typography & Layout
- Font: Use a clean sans-serif (Noto Sans SC for Chinese, Inter/Helvetica for English)
- Margins: 0.5-0.7 inch / 1.2-1.8 cm
- Font size: Name 16-18pt, section headers 12-14pt, body 10-11pt
- Consistent date format throughout (e.g., 2024.06 - 2025.03)
- Use em-dash (—) or pipe (|) as separators, not slashes
- Bold project/company names, not the descriptions
- Keep color minimal — monochrome + one accent color at most
- PDF output preferred (preserves formatting across systems)

## Chinese Campus Recruitment Specifics (国内校招特别说明)

For 国内校招/春招/秋招:
- Title the resume with your name, not "个人简历"
- Expected graduation date is critical — always include it
- 985/211 status matters; if your school isn't in those tiers (双非), compensate with strong projects, competitions, and internship experience
- For 双非 students: lead with your strongest projects or internship, not education.把最亮的东西放在最前面，让 HR 在 30 秒内被你的实力而不是学校标签打动
- Political status (党员) is sometimes required on application forms but optional on resumes
- "意向岗位" (target position) at the top helps HR route your resume quickly
- Include "求职意向：后端开发工程师（实习）" style line if applying through campus portals

### 关于人工筛选偏见的应对
人工初筛简历不可避免带有个人偏好和偏见（对学校、格式、排版的主观感受）。应对策略：
- 内容为王：无论筛选者的偏好如何，扎实的项目经历和量化成果是最硬的通行证
- 格式上做到"不减分"：不需要花哨设计，但要确保排版整洁、层次分明、没有低级错误
- 针对 AI 初筛优化关键词：很多大厂（字节、阿里等）会先用系统做关键词匹配，确保简历中包含 JD 里的核心技术词
- 多渠道投递：内推 > 官网直投 > 招聘平台，内推可以跳过很多初筛偏见

## Workflow

When a user asks for resume help:

1. **Gather information**: Ask what role they're targeting, what projects/experience they have, and what tech stack they use. Check memory for existing context first.
2. **Draft**: Write the resume content following the structure above.
3. **Review pass**: Check every bullet against the XYZ formula. Cut anything vague.
4. **Format**: If the user wants a file, use the docx or pdf skill to produce a professionally formatted document.
5. **Iterate**: Present the draft and ask for feedback. Common revisions: reordering sections, expanding/condensing projects, adjusting for a specific company's JD.

## Reference

For detailed templates, example resumes, and action verb lists, see `references/templates.md`.

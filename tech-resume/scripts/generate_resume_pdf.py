#!/usr/bin/env python3
"""
Resume PDF Generator — produces professional, ATS-friendly tech resumes via HTML→PDF.

Usage:
    python generate_resume_pdf.py resume_data.json output.pdf [--theme minimal|modern|bold]

Uses weasyprint for reliable CJK + Latin mixed rendering, precise CSS control,
and professional typography. The JSON input schema is documented at the bottom.
"""

import json
import sys
import re
import html as html_mod

# ---------------------------------------------------------------------------
# Color Themes
# ---------------------------------------------------------------------------

THEMES = {
    "minimal": {
        "primary": "#2C3E50",
        "accent": "#2C3E50",
        "section_line": "#2C3E50",
        "text": "#333333",
        "subtext": "#666666",
        "metric": "#1A1A1A",
        "link": "#2C3E50",
    },
    "modern": {
        "primary": "#1B4F72",
        "accent": "#2E86C1",
        "section_line": "#2E86C1",
        "text": "#2C3E50",
        "subtext": "#5D6D7E",
        "metric": "#1B4F72",
        "link": "#2E86C1",
    },
    "bold": {
        "primary": "#1A1A2E",
        "accent": "#E94560",
        "section_line": "#E94560",
        "text": "#1A1A2E",
        "subtext": "#555555",
        "metric": "#E94560",
        "link": "#E94560",
    },
}


# ---------------------------------------------------------------------------
# HTML Generation
# ---------------------------------------------------------------------------

def escape(text):
    """HTML-escape text but preserve our ** markers for later processing."""
    return html_mod.escape(str(text))


def highlight_metrics(text, color):
    """Convert **bold** markers to colored bold spans."""
    # First escape HTML, but we need to handle ** before escaping
    # Split on ** markers, alternate between normal and bold
    parts = text.split("**")
    result = []
    for i, part in enumerate(parts):
        escaped = html_mod.escape(part)
        if i % 2 == 1:  # Inside ** markers
            result.append(f'<strong style="color:{color}">{escaped}</strong>')
        else:
            result.append(escaped)
    return "".join(result)


def generate_html(data, theme="modern"):
    """Generate a complete HTML resume from structured data."""
    colors = THEMES.get(theme, THEMES["modern"])

    header = data.get("header", {})
    sections = data.get("sections", [])

    # Build contact line
    contact_parts = []
    if header.get("phone"):
        contact_parts.append(header["phone"])
    if header.get("email"):
        email = html_mod.escape(header["email"])
        contact_parts.append(f'<a href="mailto:{email}">{email}</a>')
    if header.get("github"):
        gh = html_mod.escape(header["github"])
        contact_parts.append(f'<a href="https://{gh}">{gh}</a>')
    if header.get("blog"):
        blog = html_mod.escape(header["blog"])
        contact_parts.append(f'<a href="https://{blog}">{blog}</a>')
    if header.get("linkedin"):
        li = html_mod.escape(header["linkedin"])
        contact_parts.append(f'<a href="https://{li}">{li}</a>')
    if header.get("location"):
        contact_parts.append(html_mod.escape(header["location"]))

    # Build sections HTML
    sections_html = []
    for section in sections:
        stype = section.get("type", "")
        title = html_mod.escape(section.get("title", ""))

        section_content = f'''
        <div class="section">
            <h2>{title}</h2>
            <div class="section-line"></div>
        '''

        if stype == "skills":
            for item in section.get("items", []):
                cat = html_mod.escape(item.get("category", ""))
                vals = html_mod.escape(item.get("values", ""))
                section_content += f'<div class="skill-line"><strong>{cat}:</strong> {vals}</div>\n'

        elif stype == "experience":
            for exp in section.get("items", []):
                company = html_mod.escape(exp.get("company", ""))
                role = html_mod.escape(exp.get("role", ""))
                dates = html_mod.escape(exp.get("dates", ""))
                tech = html_mod.escape(exp.get("tech", ""))

                meta_parts = []
                if dates:
                    meta_parts.append(dates)
                if tech:
                    meta_parts.append(tech)

                section_content += f'''
                <div class="entry">
                    <div class="entry-header">
                        <span class="entry-title"><strong>{company}</strong>{f" — {role}" if role else ""}</span>
                        <span class="entry-date">{dates}</span>
                    </div>
                '''
                if tech:
                    section_content += f'<div class="entry-meta">{tech}</div>\n'

                section_content += '<ul class="bullets">\n'
                for bullet in exp.get("bullets", []):
                    text = highlight_metrics(bullet, colors["metric"])
                    section_content += f'<li>{text}</li>\n'
                section_content += '</ul></div>\n'

        elif stype == "projects":
            for proj in section.get("items", []):
                name = html_mod.escape(proj.get("name", ""))
                desc = html_mod.escape(proj.get("description", ""))
                tech = html_mod.escape(proj.get("tech", ""))
                link = proj.get("link", "")

                meta_parts = []
                if tech:
                    meta_parts.append(tech)
                if link:
                    link_esc = html_mod.escape(link)
                    meta_parts.append(f'<a href="https://{link_esc}">{link_esc}</a>')

                section_content += f'''
                <div class="entry">
                    <div class="entry-header">
                        <span class="entry-title"><strong>{name}</strong>{f" — {desc}" if desc else ""}</span>
                    </div>
                '''
                if meta_parts:
                    section_content += f'<div class="entry-meta">{" | ".join(meta_parts)}</div>\n'

                section_content += '<ul class="bullets">\n'
                for bullet in proj.get("bullets", []):
                    text = highlight_metrics(bullet, colors["metric"])
                    section_content += f'<li>{text}</li>\n'
                section_content += '</ul></div>\n'

        elif stype == "education":
            for edu in section.get("items", []):
                school = html_mod.escape(edu.get("school", ""))
                degree = html_mod.escape(edu.get("degree", ""))
                dates = html_mod.escape(edu.get("dates", ""))

                section_content += f'''
                <div class="entry">
                    <div class="entry-header">
                        <span class="entry-title"><strong>{school}</strong> — {degree}</span>
                        <span class="entry-date">{dates}</span>
                    </div>
                '''
                for detail in edu.get("details", []):
                    section_content += f'<div class="edu-detail">{highlight_metrics(detail, colors["metric"])}</div>\n'
                section_content += '</div>\n'

        elif stype == "summary":
            for line in section.get("items", []):
                text = highlight_metrics(line, colors["metric"])
                section_content += f'<p class="summary-text">{text}</p>\n'

        elif stype == "other":
            section_content += '<ul class="bullets other-list">\n'
            for item in section.get("items", []):
                text = highlight_metrics(item, colors["metric"])
                section_content += f'<li>{text}</li>\n'
            section_content += '</ul>\n'

        section_content += '</div>\n'
        sections_html.append(section_content)

    # Target position badge
    target_html = ""
    if header.get("target_position"):
        tp = html_mod.escape(header["target_position"])
        target_html = f'<div class="target-position">{tp}</div>'

    name_html = html_mod.escape(header.get("name", ""))
    contact_html = " &nbsp;|&nbsp; ".join(contact_parts)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
@page {{
    size: A4;
    margin: 15mm 16mm 15mm 16mm;
}}

* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

body {{
    font-family: "Noto Sans SC", "Noto Sans CJK SC", "Source Han Sans SC",
                 "PingFang SC", "Microsoft YaHei", "Droid Sans Fallback",
                 "Helvetica Neue", Helvetica, Arial, sans-serif;
    font-size: 9.5pt;
    line-height: 1.45;
    color: {colors['text']};
    -webkit-font-smoothing: antialiased;
}}

a {{
    color: {colors['link']};
    text-decoration: none;
}}

/* ---- Header ---- */
.header {{
    margin-bottom: 4mm;
}}

.name {{
    font-size: 20pt;
    font-weight: 700;
    color: {colors['primary']};
    line-height: 1.2;
    margin-bottom: 2mm;
}}

.target-position {{
    font-size: 10pt;
    color: {colors['accent']};
    margin-bottom: 1.5mm;
    font-weight: 500;
}}

.contact {{
    font-size: 8.5pt;
    color: {colors['subtext']};
    line-height: 1.5;
}}

/* ---- Sections ---- */
.section {{
    margin-top: 4mm;
}}

h2 {{
    font-size: 12pt;
    font-weight: 700;
    color: {colors['primary']};
    margin-bottom: 1.5mm;
    letter-spacing: 0.3pt;
}}

.section-line {{
    height: 1.2px;
    background: {colors['section_line']};
    margin-bottom: 2.5mm;
}}

/* ---- Entries (experience, projects, education) ---- */
.entry {{
    margin-bottom: 3mm;
}}

.entry-header {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 0.8mm;
}}

.entry-title {{
    font-size: 10pt;
    color: {colors['text']};
}}

.entry-date {{
    font-size: 8.5pt;
    color: {colors['subtext']};
    white-space: nowrap;
    margin-left: 8mm;
}}

.entry-meta {{
    font-size: 8.5pt;
    color: {colors['subtext']};
    margin-bottom: 1mm;
}}

/* ---- Bullets ---- */
.bullets {{
    list-style: none;
    padding-left: 0;
}}

.bullets li {{
    position: relative;
    padding-left: 3.5mm;
    margin-bottom: 0.6mm;
    font-size: 9.5pt;
    line-height: 1.45;
}}

.bullets li::before {{
    content: "•";
    position: absolute;
    left: 0;
    color: {colors['accent']};
    font-weight: bold;
}}

/* ---- Skills ---- */
.skill-line {{
    font-size: 9.5pt;
    margin-bottom: 0.5mm;
    line-height: 1.5;
}}

/* ---- Education details ---- */
.edu-detail {{
    font-size: 9pt;
    color: {colors['subtext']};
    margin-top: 0.5mm;
}}

/* ---- Summary ---- */
.summary-text {{
    font-size: 9.5pt;
    line-height: 1.5;
    margin-bottom: 1mm;
}}

/* ---- Other ---- */
.other-list li {{
    font-size: 9pt;
}}
</style>
</head>
<body>

<div class="header">
    <div class="name">{name_html}</div>
    {target_html}
    <div class="contact">{contact_html}</div>
</div>

{"".join(sections_html)}

</body>
</html>"""

    return html


# ---------------------------------------------------------------------------
# PDF Conversion
# ---------------------------------------------------------------------------

def html_to_pdf(html_content, output_path):
    """Convert HTML string to PDF using weasyprint."""
    import weasyprint
    doc = weasyprint.HTML(string=html_content)
    doc.write_pdf(output_path)
    print(f"Resume PDF saved to: {output_path}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def build_resume_pdf(data, output_path, theme="modern"):
    html = generate_html(data, theme)
    # Also save the HTML for debugging
    html_path = output_path.rsplit(".", 1)[0] + ".html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    html_to_pdf(html, output_path)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python generate_resume_pdf.py <data.json> <output.pdf> [--theme minimal|modern|bold]")
        sys.exit(1)

    data_path = sys.argv[1]
    output_path = sys.argv[2]
    theme = "modern"

    if "--theme" in sys.argv:
        idx = sys.argv.index("--theme")
        if idx + 1 < len(sys.argv):
            theme = sys.argv[idx + 1]

    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    build_resume_pdf(data, output_path, theme=theme)


# ---------------------------------------------------------------------------
# JSON Schema Reference
# ---------------------------------------------------------------------------
#
# {
#   "header": {
#     "name": "张三",
#     "target_position": "后端开发工程师（实习）",   // optional
#     "phone": "138-xxxx-xxxx",
#     "email": "zhangsan@email.com",
#     "github": "github.com/zhangsan",              // optional
#     "blog": "zhangsan.dev",                       // optional
#     "linkedin": "linkedin.com/in/zhangsan",       // optional
#     "location": "San Francisco, CA"               // optional
#   },
#   "sections": [
#     {
#       "type": "skills",
#       "title": "技术栈",
#       "items": [
#         {"category": "语言", "values": "Go, Java, Python, TypeScript"},
#         {"category": "框架", "values": "Gin, Spring Boot, React"}
#       ]
#     },
#     {
#       "type": "experience",
#       "title": "实习经历",
#       "items": [
#         {
#           "company": "XX科技",
#           "role": "后端开发实习生",
#           "dates": "2025.01 - 2025.06",
#           "tech": "",
#           "bullets": [
#             "设计并实现用户画像标签系统，**P99延迟降至60ms**",
#             "搭建自动化测试框架，覆盖率提升至**82%**"
#           ]
#         }
#       ]
#     },
#     {
#       "type": "projects",
#       "title": "项目经历",
#       "items": [
#         {
#           "name": "OfferView",
#           "description": "AI模拟面试平台",
#           "tech": "Go, React, Vercel AI SDK",
#           "link": "github.com/xxx/offerview",
#           "bullets": ["搭建全栈AI面试平台，支持多轮对话模拟"]
#         }
#       ]
#     },
#     {
#       "type": "education",
#       "title": "教育背景",
#       "items": [
#         {
#           "school": "XX大学",
#           "degree": "软件工程（本科）",
#           "dates": "2022.09 - 2026.06（预计）",
#           "details": [
#             "GPA：3.6/4.0 | 相关课程：数据结构、操作系统",
#             "校级一等奖学金（Top 5%）"
#           ]
#         }
#       ]
#     },
#     {
#       "type": "summary",
#       "title": "个人简介",
#       "items": ["3年产品经理经验，转型前端开发..."]
#     },
#     {
#       "type": "other",
#       "title": "其他",
#       "items": [
#         "LeetCode：300+ 题，周赛 Rating **1800+**",
#         "开源贡献：为 CloudWeGo/Eino 提交 PR"
#       ]
#     }
#   ]
# }

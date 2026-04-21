"""
Daily AI Newsletter Generator
Generates a newsletter using Claude + web search, then sends it via Gmail.
"""

import anthropic
import smtplib
import os
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# ── Configuration ────────────────────────────────────────────────────────────

TOPICS = [
    "LLMs & new AI models",
    "AI tools & product launches",
    "AI research papers & breakthroughs",
    "AI startups & funding",
    "OpenAI, Anthropic, Google DeepMind news",
    "Open source AI releases",
    "AI agents & robotics",
    "Enterprise AI",
]

# ── Newsletter Generation ─────────────────────────────────────────────────────

def generate_newsletter() -> str:
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    today = datetime.now().strftime("%A, %B %d, %Y")
    topic_list = ", ".join(TOPICS)

    prompt = f"""You are an expert AI technology journalist. Today is {today}.

Search the web for the very latest AI news, tool launches, research, and innovations from the past 24-48 hours.
Cover these topics: {topic_list}.

Write a sharp, information-dense daily newsletter. Structure it EXACTLY like this:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🤖 THE AI BRIEF — {today}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📰 HEADLINE STORY
[1-2 paragraphs on the single biggest AI development today]

🔧 NEW TOOLS & LAUNCHES
• [Tool name]: [One-line description of what it does and why it matters]
• [repeat for 3-5 tools]

🧪 RESEARCH SPOTLIGHT
• [Paper/Breakthrough]: [What was found and why it's significant]
• [repeat for 2-3 items]

💼 INDUSTRY & BUSINESS
• [Company/Event]: [Funding rounds, partnerships, acquisitions, exec moves]
• [repeat for 3-4 items]

🌐 OPEN SOURCE HIGHLIGHTS
• [Project/Release]: [What it is and why developers care]
• [repeat for 2-3 items]

⚡ QUICK BITES
• [One-line update]
• [One-line update]
• [One-line update]
• [One-line update]
• [One-line update]

💡 THIS WEEK'S TAKEAWAY
[2-3 sentences on the broader trend these stories point to]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Use only real news from web search. Be specific — name the tools, companies, papers, and numbers. No filler."""

    print("Calling Claude API with web search...")
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2000,
        tools=[{"type": "web_search_20250305", "name": "web_search"}],
        messages=[{"role": "user", "content": prompt}],
    )

    # Extract text from response (skip tool use blocks)
    newsletter_text = ""
    for block in response.content:
        if block.type == "text":
            newsletter_text += block.text

    print("Newsletter generated successfully.")
    return newsletter_text


# ── HTML Email Formatting ─────────────────────────────────────────────────────

def text_to_html(text: str) -> str:
    """Convert plain-text newsletter to a clean HTML email."""
    today = datetime.now().strftime("%A, %B %d, %Y")

    lines = text.split("\n")
    html_lines = []

    for line in lines:
        line = line.strip()
        if not line:
            html_lines.append("<br>")
        elif line.startswith("━"):
            html_lines.append("<hr style='border:none;border-top:1px solid #e2e8f0;margin:16px 0;'>")
        elif line.startswith("🤖") or "THE AI BRIEF" in line:
            html_lines.append(f"<h1 style='font-size:22px;font-weight:600;color:#1a202c;margin:0 0 4px;'>{line}</h1>")
        elif any(line.startswith(e) for e in ["📰", "🔧", "🧪", "💼", "🌐", "⚡", "💡"]):
            html_lines.append(f"<h2 style='font-size:15px;font-weight:600;color:#2d3748;margin:20px 0 8px;border-left:3px solid #4299e1;padding-left:10px;'>{line}</h2>")
        elif line.startswith("•"):
            html_lines.append(f"<p style='margin:6px 0 6px 12px;color:#4a5568;font-size:14px;line-height:1.7;'>• {line[1:].strip()}</p>")
        else:
            html_lines.append(f"<p style='margin:8px 0;color:#2d3748;font-size:14px;line-height:1.8;'>{line}</p>")

    body = "\n".join(html_lines)

    return f"""
<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="margin:0;padding:0;background:#f7fafc;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background:#f7fafc;padding:32px 0;">
    <tr><td align="center">
      <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:12px;border:1px solid #e2e8f0;overflow:hidden;max-width:600px;">

        <!-- Header -->
        <tr><td style="background:linear-gradient(135deg,#1a202c 0%,#2d3748 100%);padding:28px 32px;">
          <p style="margin:0;font-size:11px;letter-spacing:0.12em;text-transform:uppercase;color:#90cdf4;font-weight:500;">Daily AI Intelligence</p>
          <h1 style="margin:6px 0 0;font-size:24px;font-weight:700;color:#ffffff;">The AI Brief</h1>
          <p style="margin:4px 0 0;font-size:13px;color:#a0aec0;">{today}</p>
        </td></tr>

        <!-- Content -->
        <tr><td style="padding:28px 32px;">
          {body}
        </td></tr>

        <!-- Footer -->
        <tr><td style="background:#f7fafc;padding:20px 32px;border-top:1px solid #e2e8f0;">
          <p style="margin:0;font-size:12px;color:#a0aec0;text-align:center;">
            Generated by your personal AI Newsletter Agent · Powered by Claude + Web Search
          </p>
        </td></tr>

      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ── Email Sending ─────────────────────────────────────────────────────────────

def send_email(newsletter_text: str):
    sender = os.environ["EMAIL_SENDER"]
    password = os.environ["EMAIL_PASSWORD"]
    recipient = os.environ["EMAIL_RECIPIENT"]
    today = datetime.now().strftime("%b %d, %Y")

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"🤖 The AI Brief — {today}"
    msg["From"] = f"AI Newsletter <{sender}>"
    msg["To"] = recipient

    # Plain text fallback
    msg.attach(MIMEText(newsletter_text, "plain"))
    # HTML version
    msg.attach(MIMEText(text_to_html(newsletter_text), "html"))

    print(f"Sending email to {recipient}...")
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.sendmail(sender, recipient, msg.as_string())

    print("Email sent successfully!")


# ── Main ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print(f"Starting newsletter generation at {datetime.now()}")
    newsletter = generate_newsletter()
    print("\n--- PREVIEW ---\n")
    print(newsletter[:500] + "...\n")
    send_email(newsletter)
    print("Done!")

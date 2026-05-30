import requests
import smtplib
import time
from email.mime.text import MIMEText

# ── API Credentials ───────────────────────────────────────────────────────────
# Replace these with your actual keys before running:
# - HUNTER_API_KEY: get from hunter.io/api-keys
# - ANTHROPIC_API_KEY: get from console.anthropic.com
# - GMAIL_ADDRESS: your outreach Gmail address
# - GMAIL_APP_PASSWORD: 16-char app password from myaccount.google.com/apppasswords
HUNTER_API_KEY = "your_hunter_api_key_here"
ANTHROPIC_API_KEY = "your_anthropic_api_key_here"
GMAIL_ADDRESS = "your.outreach@gmail.com"
GMAIL_APP_PASSWORD = "your_16_character_app_password"


def find_email(domain):
    """
    Takes a company domain and returns a list of contacts using Hunter.io API.
    Prints each contact's name, email, and position.
    Handles cases where position or name fields may be missing (None).
    """
    response = requests.get(
        "https://api.hunter.io/v2/domain-search",
        params={
            "domain": domain,
            "api_key": HUNTER_API_KEY
        }
    )
    data = response.json()
    emails = data["data"]["emails"]

    print(f"\n--- Contacts found at {domain} ---")
    for person in emails:
        print(f"Name: {person['first_name']} {person['last_name']}")
        print(f"Email: {person['value']}")
        print(f"Position: {person['position']}")
        print("---")

    return emails


def generate_email(brand_name, first_name, position):
    """
    Uses Claude API to generate a personalized cold outreach email.
    Focuses on ad creatives and paid social media use case.
    Returns the generated email as a plain text string (no markdown).
    """
    response = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        },
        json={
            "model": "claude-sonnet-4-5",
            "max_tokens": 1000,
            "messages": [
                {
                    "role": "user",
                    "content": f"""Write a cold outreach email to {first_name}, who is the {position} at {brand_name}.

We are Fliption — the AI tool revolutionizing fashion ad creatives. Brands upload their clothing and get professional model photos ready for Meta, TikTok, and Instagram ads in minutes. No photoshoots. No studios. No models. Just scroll-stopping ad creatives at a fraction of the cost.

Guidelines:
- Do NOT include a subject line in the email body
- Keep it under 100 words
- Write it like an ad — punchy, exciting, benefit driven
- Focus on how Fliption transforms their ad creative workflow
- Emphasize speed, cost savings, and volume of creatives they can produce but do NOT invent specific statistics or percentages
- End with a clear call to action question
- Do NOT use markdown, asterisks, or any bold formatting — plain text only

Sign off exactly like this:
Florian Kirsch
AI Innovation Accelerator Technical Fellow, Fliption
Email: fliption.outreach@gmail.com
Website: www.fliption.com
6 MetroTech Center, Brooklyn, NY 11201"""
                }
            ]
        }
    )
    data = response.json()
    return data["content"][0]["text"]


def send_email(to_email, subject, body):
    """
    Sends a plain text email via Gmail SMTP using SSL on port 465.
    Logs success or error to the console.
    """
    try:
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = GMAIL_ADDRESS
        msg["To"] = to_email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
            server.send_message(msg)
            print(f"Email sent to {to_email}")
    except Exception as e:
        print(f"Error sending to {to_email}: {e}")


def run_outreach(domain):
    """
    Main pipeline function:
    1. Finds contacts at the given domain via Hunter.io
    2. Filters for marketing/brand/creative/ecommerce/digital roles
    3. Generates a personalized email via Claude
    4. Sends it to the matched contact
    Only sends to the first matching contact per domain.
    """
    # Target job title keywords — edit this list to expand or narrow targeting
    keywords = ["marketing", "brand", "creative", "content", "ecommerce", "digital"]
    emails = find_email(domain)

    for person in emails:
        # Skip contacts with no position listed to avoid errors
        if any(word in (person["position"] or "").lower() for word in keywords):
            email_body = generate_email(domain, person["first_name"], person["position"])
            send_email(
                person["value"],
                f"Cut Your Ad Creative Costs for {domain} — AI Model Photos in Minutes",
                email_body
            )
            break  # Stop after first match per domain


# ── Run Outreach ──────────────────────────────────────────────────────────────
# Add target fashion brand domains below — one per line
# Example: "zara.com", "fashionnova.com", "aritzia.com"
domains = ["brand1.com", "brand2.com", "brand3.com"]

for domain in domains:
    run_outreach(domain)
    time.sleep(30)  # Wait 30 seconds between sends to avoid rate limiting

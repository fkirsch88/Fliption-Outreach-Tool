import requests
import smtplib
import time
from email.mime.text import MIMEText

# ── API Credentials ───────────────────────────────────────────────────────────
# Replace these with your actual keys before running
HUNTER_API_KEY = "your_hunter_api_key_here"
ANTHROPIC_API_KEY = "your_anthropic_api_key_here"
GMAIL_ADDRESS = "your.fliption@gmail.com"
GMAIL_APP_PASSWORD = "your_16_character_app_password"


def find_email(domain):
    """
    Takes a company domain and returns a list of contacts using Hunter.io API.
    Prints each contact's name, email, position, and confidence score.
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

    # Print all contacts found at the domain
    print(f"\n--- Contacts found at {domain} ---")
    for person in emails:
        print(f"Name: {person['first_name']} {person['last_name']}")
        print(f"Email: {person['value']}")
        print(f"Position: {person['position']}")
        print("---")

    return emails


def generate_email(brand_name, first_name, position):
    """
    Uses Claude API to generate a personalized cold email.
    Takes brand name, contact's first name, and their position as inputs.
    Returns the generated email as a string.
    """
    response = requests.post(
        "https://api.anthropic.com/v1/messages",
        # Headers authenticate the request to Anthropic
        headers={
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        },
        # Request body — specifies model, token limit, and the prompt
        json={
            "model": "claude-sonnet-4-5",
            "max_tokens": 1000,
            "messages": [
                {
                    "role": "user",
                    "content": f"Write a short cold email to {first_name}, who is the {position} at {brand_name}. We are Fliption, an AI tool that lets fashion brands upload clothing and instantly generate professional model photos without a photoshoot. Keep it under 100 words, friendly, and end with a question. Sign the email as Florian from Fliption. Include this address at the bottom: 6 MetroTech Center, Brooklyn, NY 11201."
                }
            ]
        }
    )
    data = response.json()
    # Extract the email text from Claude's response
    return data["content"][0]["text"]


def send_email(to_email, subject, body):
    """
    Sends an email via Gmail SMTP using the Fliption outreach account.
    Uses SSL encryption on port 465 for secure sending.
    """
    try:
        # Build the email message object
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = GMAIL_ADDRESS
        msg["To"] = to_email

        # Connect to Gmail's SMTP server and send
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
            server.send_message(msg)
            print(f"Email sent to {to_email}")
    except Exception as e:
        print(f"Error: {e}")


def run_outreach(domain):
    """
    Main pipeline function. Takes a domain, finds the best marketing
    or brand contact, generates a personalized email, and sends it.
    """
    # Keywords to identify the right person to contact
    keywords = ["marketing", "brand", "creative", "content"]
    emails = find_email(domain)

    for person in emails:
        # Find the first person whose position matches our target keywords
        if any(word in person["position"].lower() for word in keywords):
            execute = generate_email(domain, person["first_name"], person["position"])
            send_email(person["value"], "Quick question about your brand", execute)
            break  # Stop after finding and emailing the first match


# ── Run Outreach ──────────────────────────────────────────────────────────────
# Add target fashion brand domains here
domains = ["brand1.com", "brand2.com", "brand3.com"]

for domain in domains:
    run_outreach(domain)
    time.sleep(30)  # Wait 30 seconds between emails to avoid spam filters
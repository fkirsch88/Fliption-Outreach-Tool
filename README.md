# Fliption AI Outreach Pipeline

An automated cold email outreach tool built for [Fliption](https://fliption.com) — an AI startup that lets fashion brands generate professional model photos without a photoshoot.

## What it does

1. Takes a list of fashion brand domains
2. Finds the best marketing or brand contact using Hunter.io API
3. Uses Claude AI to write a personalized cold email for each brand
4. Automatically sends the email via Gmail
5. Waits 30 seconds between sends to avoid spam filters

## Tech Stack

- Python
- Hunter.io API — contact discovery
- Anthropic Claude API — AI email personalization
- Gmail SMTP — automated sending

## Setup

### 1. Install dependencies
pip install requests

### 2. Add your API keys
Replace the placeholder values at the top of the file:
- HUNTER_API_KEY — from hunter.io
- ANTHROPIC_API_KEY — from console.anthropic.com
- GMAIL_ADDRESS — your outreach Gmail address
- GMAIL_APP_PASSWORD — Gmail App Password from Google Account settings

### 3. Add your target domains
domains = ["brand1.com", "brand2.com", "brand3.com"]

### 4. Run
python fliption_outreach_sample.py

## Why I built this

The CEO of Fliption validated that cold email outreach to Shopify fashion brands gets responses. This tool automates that process at scale — finding the right contact, writing a personalized email using AI, and sending it automatically. Built to help Fliption reach $1M ARR.

## Author

Florian Kirsch — AI Innovation Accelerator Technical Fellow at Fliption
NYU Tandon School of Engineering

## Tools & Libraries

| Tool | Purpose |
|------|---------|
| `requests` | API calls to Hunter.io and Anthropic |
| `smtplib` | Gmail email sending |
| `email.mime.text` | Email message formatting |
| `time` | Delay between sends to avoid spam |
| Hunter.io API | Contact and email discovery |
| Anthropic Claude API | AI-powered email personalization |
| Gmail SMTP | Automated email delivery |

git add README.md
git commit -m "Add README"
git push

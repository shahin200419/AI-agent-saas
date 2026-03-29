# AI Employee MVP

A WhatsApp-first AI Employee MVP built with clean, modular FastAPI architecture.

## What it does
- Receives inbound WhatsApp messages via webhook
- Normalizes the message into a common internal schema
- Loads business context and knowledge
- Sends the message to Gemini for structured classification
- Maps the result to a business event
- Saves the record to Google Sheets
- Sends an internal notification
- Sends a WhatsApp reply to the customer

## Supported intents
- lead
- question
- booking
- order
- unknown

## Key architecture rule
Build around:
- Understand → Classify → Map Event → Trigger Action

Do not build around:
- WhatsApp → Sheet → Notification

## Quick start
1. Create a virtual environment
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill values.
4. Create a Google service account JSON file and place it in the project root.
5. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```

## WhatsApp webhook setup
Point your Meta WhatsApp webhook to:
- `GET /webhooks/whatsapp` for verification
- `POST /webhooks/whatsapp` for inbound messages

## Sheet structure recommendation
Create these tabs in your Google Sheet:
- Leads
- Questions
- Bookings
- Orders
- Unknown

The app will append rows if the sheet exists.

## Important note
This code is a strong MVP foundation. Before production, you should add:
- authentication for dashboard/admin operations
- retry queues
- durable database storage
- monitoring and alerting
- idempotency and duplicate message protection
- tenant onboarding UI

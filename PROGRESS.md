AI Health Assistant - Meta Core Progress

Last checked Meta docs on 2026-12-25
Graph API pinned v26.0

Mandatory Value Check
- Wellness only, never diagnose, provide dose / therapist or any profession claim
- Never ask for lab reports, glucose logs, or identifiable health documents.
- Disclimer in first message: "Not a doctor, medical advicor & in emergency contact your specific emergency contect.
- STOP deletes history (hashed user_id only, no name/phone stored)
- Safety red-flags -> escalate + stop, never chat through it.
- Reply in user's preferred language (Nepali/Hindi/English/Chinease/Spanish/Francis)
- check /health + /chat works

Phase 1 - Messenger webhook
- path = backend/app/api/meta_webhook.py
- Wired in main.py: /webhooks/meta
- Local test with ngrok / tunnel + fake meta payload
- Meta App created, Page linked, Callback URL verified (hub.challenge)
- 5-sec 200 OK, signature verified, idempotency by mid
- 20-user pilot in Messenger (Biratnager, Itahari, Dharan)
- Metrics: Completion rate, safety escalation correct, Day-7 retention

Phase 2 - WhatsApp (same webhook, different payload)
- WhatsApp Business number + same / webhook/meta
- 24h window + message tags for reminders
- STOP keyword deletes chat history and Nepali plus other language test.

Phase 3 - Ray-Ban
- Muse / glasses API and country availability of Muse
- voice only check-in.
- "Hey Meta, log my walk / remind me to walk" -> same /chat logic

Weekly Meta check (every monday)
- Check Meta Graph API changelog: Still v26.0? Any webhook change?
- Check Meta AI / Muse health policy: Any new "must not" rule?
- Check Ray-Ban: Muse available? Supporting Country launch? Public API?  

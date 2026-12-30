# Template library: Enquiry management

## E1. New enquiry, instant reply (inside the window)
```
Hi [NAME], thanks for your enquiry about [PROPERTY/AREA]. I'm [AGENT] from [BRAND].
To share the right options, is this to buy or to rent?
```
Quick replies: Buy · Rent · Invest

## E2. Requirement confirmation
```
Got it, here's what I've noted:
• [BUY/RENT] · [CONFIG]
• Areas: [AREAS]
• Budget: [BUDGET]
• Timeline: [TIMELINE]
Anything to add or change?
```

## E3. Property recommendation (matches the stated requirement)
```
Based on your requirement, here are 2 options:
1) [CONFIG], [AREA] · [PRICE] · [KEY FACT]
2) [CONFIG], [AREA] · [PRICE] · [KEY FACT]
Reply 1 or 2 for photos and a video.
```
Inside the window: free. Outside: MARKETING template.

## E4. Follow-up (no reply)
```
Hi [NAME], just checking in on your search for a [CONFIG] in [AREA]. Should I keep sending options?
```
Quick replies: Yes, please · Paused for now · Stop messages

## E5. Out-of-hours auto-reply
```
Thanks for your message. Our team is available [HOURS]. We'll reply by [TIME]. For urgent visits, call [CONTACT].
```

## E6. Portal or ad lead (first contact via template, opted in on the form)
Template `enquiry_ack_v1` (UTILITY if it only acknowledges the requested info. Avoid adding other listings):
"Hi {{1}}, thanks for your enquiry about {{2}}. Reply to this message to get photos, price details and visit slots."

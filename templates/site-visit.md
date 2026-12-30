# Template library: Site visits

## S1. Site visit invitation (MARKETING if not requested)
```
Hi [NAME], would you like to see the [CONFIG] in [AREA] this week?
Available slots: [DAY TIME] · [DAY TIME]
Reply with a slot or suggest another time.
```

## S2. Site visit confirmation (UTILITY, customer booked)
```
Your visit is confirmed.
🏠 [PROPERTY]
📅 [DATE], [TIME]
📍 [ADDRESS / MAP LINK]
👤 [AGENT NAME], [CONTACT]
Reply 1 to reschedule or 2 to cancel.
```
Template `visit_confirmation_v1`. Body: "Your visit to {{1}} is confirmed for {{2}}. Your agent {{3}} will meet you there. Reply if you need to reschedule." Buttons: Get directions (URL), Reschedule (quick reply). Sample: {{1}} Lakeview Residency, Tower B · {{2}} Sat 14 Jun, 11:00 AM · {{3}} Riya (FICTIONAL).

## S3. Reminder, 24 h / 2 h (UTILITY)
```
Reminder: your visit to [PROPERTY] is tomorrow at [TIME].
📍 [MAP LINK]
Reply 1 to confirm or 2 to reschedule.
```

## S4. Running late / meeting point (session message)
```
I'm at the main gate of [BUILDING]. Look for [IDENTIFIER]. Call [CONTACT] if you can't find me.
```

## S5. Post-visit feedback (UTILITY if purely feedback on their visit)
```
Thanks for visiting [PROPERTY] today, [NAME].
How did it feel?
1. Liked it, want to discuss
2. Need to think
3. Not for me
```
If you add "here are other properties", it becomes MARKETING.

## S6. No-show (session/Utility)
```
Hi [NAME], we missed you at [PROPERTY] today. Would you like to pick another time?
```

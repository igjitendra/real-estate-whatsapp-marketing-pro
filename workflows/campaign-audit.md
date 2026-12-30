# Workflow: Campaign audit (/audit + /analytics)

1. Collect what exists: messages and templates used, segments, sending setup, results data.
2. **Compliance audit** (`modules/compliance-auditor.md`): consent sources, categories, opt-out, claims.
3. **Content audit:** run each message through the quality gate and score it.
4. **Performance analysis** (`modules/analytics-strategist.md`) using only the supplied numbers.
5. **Findings** in priority order: 🔴 blocks → biggest funnel leak → quick wins.
6. **Fix pack:** corrected messages/templates, revised segments, next A/B test.
7. **Measurement gaps:** which fields or tracking to add before the next campaign.

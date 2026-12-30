# CRM data structure (recommended fields)

Works with any CRM, Google Sheets, Airtable, or a database. Field names are snake_case suggestions.

## contacts / leads
| Field | Type | Notes |
|---|---|---|
| lead_id | string | primary key |
| full_name, first_name | string | first_name used in templates |
| phone_e164 | string | +countrycode, digits only; store securely |
| country, city | string | time zone derivation |
| language | enum en/hi/hinglish/... | template language |
| contact_type | enum buyer/seller/tenant/landlord/investor/nri/commercial/channel_partner/customer | |
| intent | enum buy/rent/sell/let/invest | |
| budget_min, budget_max, currency | number/string | |
| preferred_areas | list | |
| property_type, config | enum / string | e.g. apartment, 2BHK |
| timeline | enum immediate/3m/6m+/unknown | |
| lead_source | string | portal, ad, referral, walk-in, website |
| lead_status | enum new/contacted/qualified/visit_scheduled/visit_done/negotiating/won/lost/dormant | |
| lead_score | enum hot/warm/cold | |
| assigned_agent | string | |
| last_inbound_at | datetime | for the 24 h window logic |
| last_outbound_at | datetime | frequency caps |
| last_campaign_id | string | |
| **whatsapp_opt_in** | bool | **required for marketing** |
| opt_in_source, opt_in_at | string, datetime | proof of consent |
| **opted_out**, opted_out_at | bool, datetime | suppression |
| notes | text | no sensitive IDs |

## listings
listing_id · deal_type · property_type · config · size_value · size_unit · size_basis · location_area · city · price · currency · negotiable · deposit · maintenance · floor · facing · furnishing · parking · availability_date · registration_no · media_urls · owner_contact_ref · status (active/under_offer/sold/rented) · listed_at

## interactions
interaction_id · lead_id · listing_id · channel · direction (in/out) · message_type (session/template) · template_name · category · status (sent/delivered/read/failed) · error_code · timestamp

## visits
visit_id · lead_id · listing_id · scheduled_at · status (booked/confirmed/done/no_show/cancelled) · reminder_24h_sent · reminder_2h_sent · feedback · next_step

## campaigns
campaign_id · name · objective · segment_definition · template_names · sent · delivered · read · replies · qualified · visits · deals · opt_outs · spend · revenue · start_at · end_at

## Privacy
Collect the minimum needed, restrict access, set a retention period, and never put ID documents in chat logs or spreadsheets shared widely.

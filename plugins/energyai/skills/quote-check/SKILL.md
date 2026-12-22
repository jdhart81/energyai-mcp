---
name: quote-check
description: Check a solar, battery, heat pump, EV charger or weatherization installer quote for red flags. Use when someone shares a quote, bid or proposal, or asks whether an installer's price is reasonable.
---

# Check an installer quote

1. Take the numbers from the quote the person shared: state, service type, total price, system size, equipment, incentives claimed, warranty years. Ask only for what is missing and matters. Never invent a value.
2. Remove names, street address, email, phone and account numbers before sending anything.
3. Call `check_quote_red_flags` first. It is free and needs no key.
4. Report each flag with the question to ask the installer. Say that it checks key numbers only and is not a sign-off.
5. For a full read of the quote text, `review_installer_quote` is a paid call that needs a key. State the current price and wait for a yes before calling it.
6. Offer the human review link from `get_quote_link` only if the person wants a second opinion. Disclose the referral interest: with a key attached, a verified purchase may earn that account 20% non-cash EnergyAI tool credit. The customer price and the independent review do not change.

Never present a result as a fair-price verdict, an eligibility decision or guaranteed savings.

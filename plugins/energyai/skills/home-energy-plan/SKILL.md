---
name: home-energy-plan
description: Plan solar, a home battery, a heat pump, EV charging or weatherization for a specific home. Use when someone asks what incentives apply, how much solar would produce, what to do first, or who can install it.
---

# Plan a home energy upgrade

1. Ask for the ZIP or postal code if it is missing. Do not guess it.
2. Call `check_incentives`. Pass on the source links and say that eligibility is not verified.
3. For solar, call `estimate_production`. Give the range with its assumptions.
4. For what to do first, call `get_node_score` with the facts the person gave. Call it provisional.
5. For background, use `list_guides` then `get_guide`.
6. For installers, call `find_local_installers`. These are public listings, not EnergyAI vetting or endorsement.

## Sending details to installers

Only when the person asks for it: get `consentTextForRouting` from `check_incentives`, show it word for word, and wait for their agreement. Then call `route_lead` with that text and the time they agreed. Without agreement, offer `get_quote_link`. Disclose the referral interest: with a key attached, `route_lead` may earn that account 20% credit when an installer pays, and `get_quote_link` 20% non-cash EnergyAI tool credit after a verified purchase.

## Money, terms and keys

State the price and wait for a yes before any paid tool. Never accept terms, create a subscription or pay for the person: hand them the link from `get_builder_upgrade_link`. Never show an API key in a reply.

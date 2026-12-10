#!/usr/bin/env python3
"""Solar quote assistant — a complete EnergyAI recipe in one file. No key, no dependencies.

Give it the numbers from a homeowner's solar, battery or heat-pump quote and their ZIP.
It runs three free EnergyAI tools and prints a reply you can hand to the homeowner:
  1. check_quote_red_flags  - common problems in the quote, each with a question for the installer
  2. estimate_production    - a modeled yearly production range for the proposed system
  3. check_incentives       - source-linked incentive guidance for the ZIP

    python3 solar_quote_assistant.py --state VT --zip 05401 --price 33600 --kw 8.4 --credit 10080

Optional: set ENERGYAI_KEY to a free EnergyAI key (100 informational calls a day instead of 20).
The output is automated decision support, not a site survey, an eligibility decision or a human review.
"""
import argparse, json, os, sys, urllib.request

BASE = "https://api.energyaisolution.com/api/v1/agent"


def call(tool: str, args: dict) -> dict:
    headers = {"content-type": "application/json", "user-agent": os.environ.get("ENERGYAI_UA", "energyai-example-solar-quote-assistant/1")}
    if os.environ.get("ENERGYAI_KEY"):
        headers["authorization"] = "Bearer " + os.environ["ENERGYAI_KEY"]
    req = urllib.request.Request(f"{BASE}/{tool}", json.dumps({"args": args}).encode(), headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    data = body.get("data") or {}
    if data.get("status") == "free_builder_key_required":
        # The free anonymous allowance is used up. A free key restores access; the human operator
        # must authorize the EnergyAI Terms first, so this script never claims one on its own.
        sys.exit("Free no-key allowance used. How to get a free key:\n" + json.dumps(data.get("howToClaim", data), indent=2))
    if not body.get("ok"):
        sys.exit(f"{tool} failed: {body.get('error')}")
    return data


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--state", required=True, help="two-letter US state, e.g. VT")
    p.add_argument("--zip", required=True, help="5-digit ZIP")
    p.add_argument("--price", required=True, type=float, help="total price before incentives, USD")
    p.add_argument("--kw", type=float, help="system size in kW (solar)")
    p.add_argument("--type", default="solar", choices=["solar", "battery", "heat_pump"])
    p.add_argument("--ownership", default="cash", choices=["cash", "loan", "lease", "ppa"])
    p.add_argument("--warranty", type=float, help="workmanship warranty years, if stated")
    p.add_argument("--credit", type=float, help="federal tax credit the quote subtracts, USD")
    p.add_argument("--equipment", help="panel/battery/heat-pump make and model, if named")
    a = p.parse_args()

    quote = {"state": a.state, "serviceType": a.type, "priceUsd": a.price, "ownership": a.ownership}
    if a.kw: quote["systemKw"] = a.kw
    if a.warranty is not None: quote["workmanshipWarrantyYears"] = a.warranty
    if a.credit: quote["incentivesClaimed"] = [{"name": "Federal tax credit", "amountUsd": a.credit}]
    if a.equipment: quote["equipment"] = [a.equipment]

    check = call("check_quote_red_flags", quote)
    print(check.get("summary", ""))
    for f in check.get("redFlags", []):
        print(f"\n- {'Raise this' if f['severity'] == 'high' else 'Check this'}: {f['finding']}\n  Ask the installer: {f['askInstaller']}")

    if a.type == "solar" and a.kw:
        prod = call("estimate_production", {"zipCode": a.zip, "systemKw": a.kw})
        kwh = prod.get("annualProductionKwh", {})
        print(f"\nModeled production for {a.kw} kW in {prod.get('state', a.state)}: "
              f"{kwh.get('low'):,}-{kwh.get('high'):,} kWh/year (mid {kwh.get('mid'):,}). Assumptions: {json.dumps(prod.get('assumptions', {}))}")

    inc = call("check_incentives", {"zipCode": a.zip})
    print("\nIncentives to check:")
    for line in inc.get("incentives", [])[:4]:
        print(f"- {line}")

    step = check.get("nextStep") or {}
    if step.get("shareText"):
        print(f"\nOptional next step: {step['shareText']}")


if __name__ == "__main__":
    main()

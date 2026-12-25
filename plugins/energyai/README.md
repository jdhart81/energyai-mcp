# EnergyAI plugin for Claude

Home-energy planning inside Claude: solar, home batteries, heat pumps, EV charging and weatherization. By [Viridis North LLC](https://energyaisolution.com).

## Install in Claude Code

```
/plugin marketplace add jdhart81/energyai-mcp
/plugin install energyai@viridis-energyai
```

No key is needed to start.

## What you get

- The hosted EnergyAI MCP server at `https://api.energyaisolution.com/mcp`
- `quote-check`: red flags in an installer quote, with questions to ask
- `home-energy-plan`: incentives, solar production, next step and local installers

Try: "Check this solar quote: $33,600 for 8.4 kW in Vermont" or "What heat pump incentives apply in 05401?"

## Optional key and paid tools

Some tools are free with no key, more are free with a free key, and some cost $0.02 to $1.00 per call from a prepaid balance. Claude should state the price and ask before a paid call. See [current prices](https://api.energyaisolution.com/api/v1/mcp/pricing).

## What is sent

This plugin runs no local code. Tool inputs that Claude sends (such as ZIP code, quote numbers or redacted quote text) go to api.energyaisolution.com. Contact details go to installer matching only after you agree to the consent text. [Privacy policy](https://energyaisolution.com/privacy) and [terms](https://energyaisolution.com/terms).

Estimates and scores are decision support. They do not establish site suitability, incentive eligibility or savings.

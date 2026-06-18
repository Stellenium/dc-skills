<!-- GENERATED from plugin/references/COST-BENCHMARKS.md — edit the source, then run scripts/sync-references.py. Do not edit this copy. -->
# Construction & Operating Cost Benchmarks

> Regional construction costs ($/MW), power costs (cents/kWh), and labor
> indices for data center development planning.
> Skills load individual sections by H2 header -- do not load the entire file.

**As-of:** 2026-03-27
**Next review:** 2026-09-27
**Staleness warning:** 180 days

---

## North America Construction Costs

Construction costs standardized to $/MW (total project cost per MW of IT load capacity). Includes shell & core, mechanical & electrical (M&E), and site infrastructure. AI-ready facilities with liquid cooling infrastructure command significant premiums over traditional builds.

| Market | Total $/MW | Shell & Core $/MW | M&E $/MW | Facility Type | Confidence | Source |
|--------|-----------|-------------------|----------|---------------|------------|--------|
| US Average | $11.7M | $3.5-4.5M | $7.0-8.0M | Traditional | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| US Average (AI-ready) | $18-25M | $5.0-7.0M | $12-18M | AI/Liquid-cooled | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Northern Virginia | $10.5-12.0M | $3.2-4.0M | $7.0-8.0M | Traditional | confirmed | [Cushman & Wakefield 2025](https://www.cushmanwakefield.com/en/united-states/insights/data-center-development-cost-guide) |
| Dallas/Fort Worth | $9.5-11.0M | $2.8-3.5M | $6.5-7.5M | Traditional | confirmed | [Cushman & Wakefield 2025](https://www.cushmanwakefield.com/en/united-states/insights/data-center-development-cost-guide) |
| Phoenix | $10.0-12.0M | $3.0-4.0M | $7.0-8.0M | Traditional | confirmed | [Cushman & Wakefield 2025](https://www.cushmanwakefield.com/en/united-states/insights/data-center-development-cost-guide) |
| Chicago | $11.0-13.0M | $3.5-4.5M | $7.5-8.5M | Traditional | confirmed | [Cushman & Wakefield 2025](https://www.cushmanwakefield.com/en/united-states/insights/data-center-development-cost-guide) |
| Portland/Hillsboro | $10.5-12.5M | $3.2-4.0M | $7.0-8.5M | Traditional | confirmed | [Cushman & Wakefield 2025](https://www.cushmanwakefield.com/en/united-states/insights/data-center-development-cost-guide) |
| Montreal | $9.0-11.0M | $2.5-3.5M | $6.0-7.5M | Traditional | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Toronto | $11.0-13.0M | $3.5-4.5M | $7.0-8.5M | Traditional | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |

**Cost drivers:**
- AI-ready premium: +50-100% over traditional builds due to liquid cooling infrastructure, higher power density electrical, and reinforced structural requirements
- Land: $50K-$500K/acre depending on market (NoVA at premium, rural TX/AZ at low end)
- Permitting timeline: 6-18 months adds carrying costs; fast-track markets (TX, AZ) save 3-6 months
- Grid interconnection: $500K-$15M depending on capacity and utility (not included in $/MW figures above)

> Note: All figures in USD. $/MW refers to total project cost per megawatt of IT load capacity (not electrical capacity). Original sources may report in $/W or $/kW -- converted to $/MW for consistency per project convention.

---

## Europe Construction Costs

European data center construction costs generally track higher than US due to labor costs, regulatory requirements, and land constraints in core markets. All figures converted to USD at approximately 1 EUR = 1.08 USD (March 2026).

| Market | Total $/MW | Notes | Confidence | Source |
|--------|-----------|-------|------------|--------|
| Global Average | $10.7M | Baseline reference | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| London | $13.0-16.0M | Highest European market; land and labor premiums | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Amsterdam | $11.5-14.0M | FLAP-D market; moratorium lifted in some zones | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Frankfurt | $12.0-14.5M | FLAP-D market; strong demand but grid constraints | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Dublin | $11.0-13.5M | Grid moratorium easing; renewable energy requirements | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Nordics (Stockholm, Helsinki) | $9.5-12.0M | Lower cooling costs offset by logistics; abundant hydro/wind | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Paris | $12.5-15.0M | Growing market; nuclear baseload power advantage | estimated | Industry estimates |
| Madrid/Milan | $10.0-12.5M | Emerging Southern European markets | estimated | Industry estimates |

**European cost factors:**
- Energy Performance of Buildings Directive (EPBD): requires PUE < 1.3 for new builds (from 2027) -- adds ~5-10% to M&E costs
- EU Taxonomy alignment for sustainable finance may be required for institutional investors
- VAT applies to construction (17-27% depending on country; excluded from figures above)
- Prevailing wage requirements in most EU markets increase labor costs 15-30% vs US non-union markets

---

## Asia-Pacific Construction Costs

Asia-Pacific markets show the widest cost variance due to differences in land availability, labor costs, regulatory environments, and import duties on equipment.

| Market | Total $/MW | Land Cost (per acre) | Notes | Confidence | Source |
|--------|-----------|---------------------|-------|------------|--------|
| Singapore | $14.0-18.0M | $5M-15M | Moratorium partially lifted 2024; highest land costs in APAC | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Tokyo | $13.0-16.0M | $2M-8M | Earthquake-resistant construction adds 10-15%; strong demand | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Sydney | $11.5-14.0M | $1M-5M | Growing market; Western Sydney corridor emerging | confirmed | [Turner & Townsend 2025-2026](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/) |
| Mumbai | $7.0-10.0M | $500K-3M | Lower labor costs; import duties on equipment (10-20%) | estimated | Industry estimates |
| Jakarta | $7.5-10.5M | $300K-2M | Emerging market; growing hyperscale demand | estimated | Industry estimates |
| Johor Bahru (Malaysia) | $8.0-11.0M | $200K-1M | Singapore overflow market; competitive incentives | estimated | Industry estimates |
| Seoul | $12.0-15.0M | $2M-6M | Mature market; tight land supply | estimated | Industry estimates |

**APAC-specific cost factors:**
- Equipment import duties: 5-20% in India, Indonesia, Malaysia (not applicable in Singapore free trade zones)
- Seismic design: +10-15% in Tokyo, Osaka, Taipei for earthquake-resistant structures
- Cooling advantage: Singapore and tropical markets require year-round cooling (no free cooling); Nordic-style savings not available
- Land scarcity: Singapore, Tokyo, Hong Kong drive vertical construction (multi-story DC), adding 20-30% to structural costs

---

## Power Cost Benchmarks

Power costs standardized to cents/kWh for IT load. Includes utility rate, demand charges (amortized), and applicable riders. Excludes renewable energy credits (RECs) unless noted. PPA (Power Purchase Agreement) rates shown where available for comparison.

| Market | Grid Rate (cents/kWh) | PPA Rate (cents/kWh) | Rate Type | Notes | Confidence | Source |
|--------|----------------------|---------------------|-----------|-------|------------|--------|
| US Industrial Average | 7.33 | N/A | Blended | EIA 2025 industrial average | confirmed | [EIA Electric Power Monthly](https://www.eia.gov/electricity/monthly/) |
| Virginia | 6.5 | 3.5-5.0 | Dominion LGS | Largest US DC market; Dominion Energy territory | confirmed | [EIA State Profiles](https://www.eia.gov/electricity/state/) |
| Texas (ERCOT) | 4.7-8.0 | 2.5-4.5 | Deregulated | Volatile; wholesale exposure possible; solar PPA favorable | confirmed | [EIA State Profiles](https://www.eia.gov/electricity/state/) |
| Ohio | 6.5 | 4.0-5.5 | AEP/FirstEnergy | Growing DC market; competitive rates | confirmed | [EIA State Profiles](https://www.eia.gov/electricity/state/) |
| Georgia | 7.0 | 4.0-5.5 | Georgia Power | Southern Company territory; nuclear baseload | confirmed | [EIA State Profiles](https://www.eia.gov/electricity/state/) |
| Iowa | 5.5 | 2.5-4.0 | MidAmerican | Wind-rich; favorable PPA market | confirmed | [EIA State Profiles](https://www.eia.gov/electricity/state/) |
| Oregon | 5.0-6.5 | 3.0-4.5 | PGE/PacifiCorp | Hydro baseload; Hillsboro cluster | confirmed | [EIA State Profiles](https://www.eia.gov/electricity/state/) |
| Illinois | 7.0-8.0 | 3.5-5.0 | ComEd | Chicago market; nuclear baseload; deregulated | confirmed | [EIA State Profiles](https://www.eia.gov/electricity/state/) |
| Quebec | 3.5-5.0 | N/A | Hydro-Quebec | Cheapest North American power; hydro baseload | confirmed | [Hydro-Quebec Industrial Rates](https://www.hydroquebec.com/business/customer-space/rates/) |
| Nordics (avg) | 3.0-6.0 | 2.5-4.0 | Various | Hydro/wind baseload; seasonal variation | confirmed | [Eurostat Energy Statistics](https://ec.europa.eu/eurostat/web/energy/database) |

**Power cost considerations:**
- Demand charges: $5-15/kW/month in most US markets; can add 1-3 cents/kWh effective rate
- Ratchet clauses: Peak demand sets minimum billing for 6-12 months in many utility tariffs
- Renewable energy: PPAs increasingly cheaper than grid in solar/wind-rich markets (TX, IA, Nordics)
- Behind-the-meter generation: On-site solar + BESS can reduce effective rate by 20-40% in favorable markets

---

## Labor Index

Construction labor cost indices for major data center markets. Indices reflect fully burdened rates (wages + benefits + overhead) for key trades. Critical for project budgeting -- labor typically represents 35-45% of total construction cost.

| Market | Electrician ($/hr) | Mechanical ($/hr) | Controls/BMS ($/hr) | Labor Index (US avg = 100) | Union Required | Confidence | Source |
|--------|-------------------|-------------------|---------------------|---------------------------|----------------|------------|--------|
| Northern Virginia | $85-110 | $75-95 | $90-120 | 110 | Prevailing wage | confirmed | [BLS OES](https://www.bls.gov/oes/) |
| New York Metro | $120-160 | $100-130 | $110-140 | 145 | Yes (most projects) | confirmed | [BLS OES](https://www.bls.gov/oes/) |
| Chicago | $95-125 | $85-110 | $95-125 | 120 | Yes (Cook County) | confirmed | [BLS OES](https://www.bls.gov/oes/) |
| Dallas/Fort Worth | $60-85 | $55-75 | $70-95 | 80 | No | confirmed | [BLS OES](https://www.bls.gov/oes/) |
| Phoenix | $65-90 | $60-80 | $75-100 | 85 | No | confirmed | [BLS OES](https://www.bls.gov/oes/) |
| Portland/Hillsboro | $80-105 | $70-90 | $85-115 | 105 | Prevailing wage | confirmed | [BLS OES](https://www.bls.gov/oes/) |
| Atlanta | $60-80 | $55-70 | $65-90 | 75 | No | confirmed | [BLS OES](https://www.bls.gov/oes/) |
| Montreal | $55-75 (CAD) | $50-65 (CAD) | $60-85 (CAD) | 70 (USD equiv) | CCQ required | confirmed | [StatCan Labour Force](https://www.statcan.gc.ca/) |

**Labor market trends (2025-2026):**
- Skilled electrician shortage: 2-4 month lead times for large project staffing in top markets
- Traveling workforce: 15-25% premium for importing skilled trades to secondary markets
- Modular/prefab: Reduces on-site labor requirements by 30-40%; shifts cost to factory labor (typically lower-cost markets)
- AI/HPC specialty premium: Liquid cooling installation labor commands 20-30% premium over traditional HVAC trades
- Prevailing wage markets (VA, OR, IL, NY) add 15-35% to labor costs vs right-to-work states (TX, AZ, GA)

> Sources: [Bureau of Labor Statistics OES](https://www.bls.gov/oes/), [Turner & Townsend Cost Index](https://www.turnerandtownsend.com/insights/data-centre-construction-cost-index-2025-2026/), industry project data. Rates are 2025-2026 estimates and vary by project scale, contractor availability, and market conditions.

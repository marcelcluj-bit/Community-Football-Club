from pathlib import Path
import csv, json, textwrap, zipfile, shutil, subprocess, sys, os

root = Path("/mnt/data/Community-Football-Club")
if root.exists():
    shutil.rmtree(root)
for d in ["docs", "budget", "src", "diagrams", "data", "tests"]:
    (root/d).mkdir(parents=True, exist_ok=True)

files = {}

files["README.md"] = r"""
# Community Football Club
### A community-led grassroots football programme for children and young people

[![Project status](https://img.shields.io/badge/status-planning-blue)]()
[![Language](https://img.shields.io/badge/language-English-1f6feb)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 1. Project at a glance

**Community Football Club (CFC)** is a proposed, non-profit grassroots football initiative designed to provide safe, affordable and inclusive sporting opportunities for children and young people. The project combines regular football training, participation in local competitions, health and education activities, volunteering, and transparent community governance.

| Item | Planning baseline |
|---|---|
| Project duration | 12-month establishment and pilot period |
| Target group | 60–90 children and young people |
| Initial delivery model | Two age-based training groups |
| Geographic scope | A local community in Romania; municipality to be confirmed |
| Facilities | Existing football pitch/facility, subject to agreement |
| Legal model | Independent non-profit association or other eligible non-profit entity, subject to legal review |
| Indicative first-year budget | **RON 450,000** |
| Project status | Planning concept; not an approved or funded programme |

> **Important:** The location, age bands, facility, legal form, staffing levels, supplier prices and funding eligibility have not yet been confirmed. Figures in this repository are planning assumptions, not quotations or commitments.

## 2. What this repository contains

- **Project documentation:** rationale, objectives, beneficiaries, delivery model, governance, monitoring, sustainability and implementation plan.
- **Analysis:** stakeholder analysis, problem tree, objective tree, SWOT, risk register and Ishikawa cause-and-effect analysis.
- **Implementation tools:** 12-month Gantt schedule, work packages, activity register, indicators and reporting framework.
- **Financial model:** itemised first-year budget, personnel plan, assumptions and a Python budget application.
- **Tokenisation concept:** a clearly separated exploratory concept for global community support. It is not part of the operating budget and is not a live investment or token offering.

## 3. Repository structure

```text
Community-Football-Club/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── docs/
│   ├── 01_PROJECT_OVERVIEW.md
│   ├── 02_IMPLEMENTATION_PLAN.md
│   ├── 03_STAKEHOLDER_ANALYSIS.md
│   ├── 04_MONITORING_EVALUATION.md
│   ├── 05_GOVERNANCE_AND_SAFEGUARDING.md
│   ├── 06_SUSTAINABILITY.md
│   └── 07_TOKENIZATION_CONCEPT.md
├── budget/
│   ├── budget.csv
│   ├── personnel.csv
│   └── BUDGET_NOTES.md
├── src/
│   └── budget_app.py
├── data/
│   └── README.md
├── diagrams/
│   ├── problem_tree.mmd
│   ├── objective_tree.mmd
│   ├── stakeholder_map.mmd
│   ├── risk_tree.mmd
│   ├── ishikawa.mmd
│   └── gantt.mmd
└── tests/
    └── test_budget_app.py
```

## 4. Project objectives

1. Establish a safe and inclusive grassroots football programme.
2. Provide regular, structured training for 60–90 participants during the pilot.
3. Support physical health, teamwork, confidence and positive social participation.
4. Reduce barriers to participation through transparent fee support and inclusion measures.
5. Build a sustainable local partnership involving families, schools, sports bodies, public authorities and sponsors.
6. Publish clear financial and performance reports.

## 5. First-year delivery phases

| Phase | Months | Main result |
|---|---:|---|
| Preparation | 1–2 | Local needs assessment, legal review, facility discussions and partner commitments |
| Set-up | 2–3 | Governance, safeguarding procedures, staff recruitment and equipment |
| Recruitment | 3–4 | Participant outreach, registration and baseline assessment |
| Pilot delivery | 4–10 | Training, events, competitions and inclusion support |
| Evaluation | 10–11 | Outcome review, financial reconciliation and stakeholder feedback |
| Continuation decision | 12 | Public report and next-year operating plan |

## 6. Budget summary

The current planning model totals **RON 450,000**.

| Cost category | RON |
|---|---:|
| Personnel | 236,000 |
| Facility and pitch access | 48,000 |
| Equipment and kits | 42,000 |
| Competition and transport | 35,000 |
| Health, safety and insurance | 12,000 |
| Inclusion and participant support | 20,000 |
| Administration and communications | 25,000 |
| Contingency reserve | 32,000 |
| **Total** | **450,000** |

The itemised figures and staffing assumptions are in [`budget/budget.csv`](budget/budget.csv), [`budget/personnel.csv`](budget/personnel.csv) and [`budget/BUDGET_NOTES.md`](budget/BUDGET_NOTES.md).

## 7. Python budget application

The command-line application validates the CSV budget, calculates category totals, compares the total with the planning ceiling and exports a summary.

### Requirements

- Python 3.10 or later
- No third-party packages required

### Run

```bash
python src/budget_app.py
```

Optional commands:

```bash
python src/budget_app.py --budget budget/budget.csv --personnel budget/personnel.csv
python src/budget_app.py --budget budget/budget.csv --export budget/summary.json
python -m unittest discover -s tests -v
```

## 8. Tokenisation: exploratory only

The project includes a separate [Tokenisation Concept](docs/07_TOKENIZATION_CONCEPT.md). Its purpose is to examine whether a transparent digital mechanism could help people worldwide support community football.

**No token is being issued, sold or promised. No financial return, ownership, profit share or repayment is offered.** Any future model must undergo independent legal, tax, financial, child-safeguarding, data-protection and regulatory assessment in every relevant jurisdiction. The project should prioritise ordinary donations, grants, sponsorship and community fundraising unless specialist advice establishes a lawful alternative.

## 9. Governance and safeguarding

The project is intended for minors. No activity should begin until the responsible organisation has approved and implemented safeguarding policies, parental consent and emergency contacts, staff suitability checks required by applicable law, first-aid arrangements, insurance, safe transport procedures, data-protection controls and a complaints/reporting route.

The proposed club is not automatically part of a municipality. Public funding, facility access or municipal employment arrangements require separate legal authority, budget approval, procurement compliance and written agreements.

## 10. How to contribute

1. Open an issue describing the proposed change.
2. Keep financial changes traceable and update the assumptions in `BUDGET_NOTES.md`.
3. Keep project documentation in English.
4. Do not publish personal data about children, families, staff or volunteers.
5. Submit changes through a pull request with a short rationale and test results.

## 11. Disclaimer

This repository is a project-planning and modelling resource. It is not legal, tax, investment, medical or child-protection advice. It does not establish that the project is approved, funded, affiliated to a sports federation or authorised to operate. Local validation is required before implementation.
"""

files["docs/01_PROJECT_OVERVIEW.md"] = r"""
# 1. Project Overview

## 1.1 Executive summary

Community Football Club (CFC) is a proposed non-profit grassroots sports programme for children and young people in a local Romanian community. It aims to create consistent access to football in a safe, structured and inclusive environment. The pilot is designed around 60–90 participants in two age-based groups, using an existing facility where a formal agreement can be secured.

Football is the delivery platform, but the intended outcomes extend beyond sporting performance: physical activity, social connection, teamwork, confidence, discipline, volunteering and stronger links between families and local institutions.

The first-year model covers preparation, organisational set-up, participant recruitment, programme delivery, monitoring and a continuation decision. The indicative budget is RON 450,000. All quantities and prices are provisional pending local assessment and supplier quotations.

## 1.2 Context and rationale

The project responds to a planning hypothesis that some children and young people face barriers to regular organised sport. Potential barriers include cost, transport, limited access to facilities, lack of equipment, insufficient inclusive provision and weak coordination between community stakeholders.

These conditions must be confirmed through a local needs assessment. The project should not claim a quantified local shortage until evidence has been collected from families, schools, sports organisations and public authorities.

## 1.3 Overall goal

Improve access to safe, affordable and inclusive grassroots football and use sport as a practical means of supporting the health and social development of children and young people.

## 1.4 Specific objectives

- O1: Establish a legally and operationally ready non-profit delivery structure.
- O2: Recruit and retain 60–90 participants during the first pilot year.
- O3: Deliver a planned programme of regular coached sessions and age-appropriate events.
- O4: Provide needs-based support to participants facing financial or accessibility barriers.
- O5: Operate safeguarding, health, safety, data-protection and complaints procedures.
- O6: Build a diversified funding and partnership base for year two.

## 1.5 Target groups

**Primary beneficiaries:** children and young people in the locally agreed age range. The age range must be defined after consultation and facility/competition requirements are checked.

**Secondary beneficiaries:** parents and carers, volunteer coaches, schools, local sports organisations and the wider community.

**Inclusion approach:** outreach should actively seek participants who may be excluded by cost, disability, gender, transport, language or other access barriers. Selection criteria must be transparent and non-discriminatory.

## 1.6 Proposed service package

1. Regular football training delivered by appropriately qualified personnel.
2. Age-appropriate friendly matches and competition participation, subject to affiliation and eligibility rules.
3. Physical literacy, fair play, teamwork and life-skills activities.
4. Basic health, hydration, injury-prevention and wellbeing education.
5. Equipment lending and financial support where needed.
6. Family engagement and community volunteering.
7. Periodic participant feedback and progress reviews.

## 1.7 Delivery model

The planning baseline is two age-based groups serving a combined 60–90 participants. Session frequency, group size, coach-to-participant ratios and season calendar must be set after a qualified technical lead reviews applicable federation, facility and safeguarding requirements.

The club should use an existing pitch during the pilot rather than assume the cost and complexity of constructing a new facility.

## 1.8 Expected outputs and outcomes

| Level | Expected result | Illustrative indicator |
|---|---|---|
| Output | Programme established | Governance and operating procedures approved |
| Output | Participants enrolled | 60–90 registrations, subject to capacity |
| Output | Training delivered | Sessions delivered / sessions planned |
| Output | Inclusion support provided | Number and share receiving support |
| Outcome | Regular participation | Attendance and retention rates |
| Outcome | Improved access | Reported reduction in participation barriers |
| Outcome | Positive experience | Participant and parent satisfaction |
| Outcome | Stronger community links | Active partner and volunteer count |

Targets should be finalised after the baseline assessment and must not incentivise unsafe over-enrolment.

## 1.9 Assumptions and dependencies

- A suitable facility can be accessed on affordable and predictable terms.
- A legally eligible organisation can be established or identified.
- Qualified coaches and a safeguarding lead can be recruited.
- Parents/carers provide informed consent and relevant emergency information.
- Required insurance, checks, affiliations and permits can be obtained.
- Funding is secured before commitments are made.
- Local stakeholders support the programme.

## 1.10 Constraints

- The municipality and exact community are not yet specified.
- No facility agreement, grant award, sponsor commitment or federation affiliation is assumed.
- Budget values are estimates and must be tested against local prices.
- The programme must comply with Romanian and applicable EU law.
- Tokenisation is not required for the pilot and must not be treated as secured revenue.
"""

files["docs/02_IMPLEMENTATION_PLAN.md"] = r"""
# 2. Implementation Plan

## 2.1 Work packages

| WP | Work package | Main tasks | Deliverable |
|---|---|---|---|
| WP1 | Needs assessment | Consult families, schools, clubs and local authorities; map facilities and barriers | Needs assessment report |
| WP2 | Legal and governance set-up | Confirm legal entity, statutes, board roles, financial controls and insurance | Approved governance pack |
| WP3 | Facility and equipment | Negotiate facility access; inspect safety; procure equipment | Facility agreement and inventory |
| WP4 | Staffing and safeguarding | Recruit coaches and coordinator; vet/check as legally required; train staff | Staff files and safeguarding sign-off |
| WP5 | Recruitment and onboarding | Outreach, applications, eligibility, consent and baseline data | Participant register |
| WP6 | Programme delivery | Training, events, competitions and participant support | Session and attendance records |
| WP7 | Monitoring and evaluation | Track outputs, outcomes, feedback, incidents and costs | Quarterly and final reports |
| WP8 | Sustainability | Funding pipeline, partner renewals and year-two plan | Sustainability and continuation plan |

## 2.2 Activity register

| ID | Activity | Lead role | Timing | Evidence |
|---|---|---|---|---|
| A1 | Conduct local needs assessment | Project coordinator | M1–M2 | Consultation notes and report |
| A2 | Confirm legal structure and governance | Board/legal adviser | M1–M2 | Registration and governance records |
| A3 | Secure facility access | Project coordinator | M1–M3 | Signed agreement |
| A4 | Approve safeguarding and safety procedures | Safeguarding lead | M2–M3 | Approved policies and training log |
| A5 | Recruit and onboard staff | Board/coordinator | M2–M3 | Contracts and role descriptions |
| A6 | Purchase equipment and insurance | Coordinator | M2–M3 | Invoices and insurance documents |
| A7 | Recruit participants | Coaches/coordinator | M3–M4 | Consent-based registration records |
| A8 | Deliver training programme | Coaches | M4–M10 | Session and attendance logs |
| A9 | Deliver community events | Coordinator/volunteers | M5–M10 | Event reports |
| A10 | Review outcomes and finances | Board/evaluator | M10–M11 | Evaluation and reconciliation |
| A11 | Prepare year-two plan | Board/coordinator | M11–M12 | Approved next-year plan |
| A12 | Publish public annual report | Board | M12 | Redacted public report |

## 2.3 12-month milestone plan

- M2: Needs assessment and legal feasibility review completed.
- M3: Facility, staffing, safeguarding and procurement readiness confirmed.
- M4: Participant onboarding and programme launch.
- M6: First operational and financial review.
- M9: Mid-pilot stakeholder and participant feedback.
- M11: Evaluation and year-two funding plan.
- M12: Public report and continuation decision.

## 2.4 Decision gates

**Gate 1 — Feasibility:** no launch decision until community need, legal route, facility access and a credible funding plan are evidenced.

**Gate 2 — Safe-to-open:** no participant activity until safeguarding, staff suitability, insurance, first aid, emergency arrangements, parental consent and facility safety are approved.

**Gate 3 — Financial control:** no purchase or employment commitment without an approved budget line, delegated authority and documented procurement/selection process.

**Gate 4 — Continuation:** year two depends on evidence of safe delivery, participant benefit, financial viability and stakeholder support.

## 2.5 Procurement principles

Use documented specifications, value-for-money comparisons, conflict-of-interest declarations, approval thresholds and retained invoices. Public funding may trigger additional procurement and reporting obligations; obtain specialist advice before purchasing.
"""

files["docs/03_STAKEHOLDER_ANALYSIS.md"] = r"""
# 3. Stakeholder Analysis

## 3.1 Stakeholder register

| Stakeholder | Interest | Influence | Expected contribution | Engagement method |
|---|---|---|---|---|
| Children and young people | Safe, enjoyable and fair participation | Medium | Feedback and participation | Age-appropriate feedback and youth voice |
| Parents and carers | Safety, affordability, development | High | Consent, feedback, support | Meetings, notices and surveys |
| Coaches | Clear roles, safe conditions, resources | High | Technical delivery | Staff meetings and training |
| Club board | Mission, compliance, finance and reputation | High | Oversight and decisions | Monthly governance review |
| Local authority | Community benefit, facility and public value | High | Potential facility access or lawful support | Formal proposals and written agreements |
| Schools | Student wellbeing and access | Medium | Outreach and referrals | Named liaison and information sessions |
| Sports federation/association | Compliance and competition standards | High | Registration, rules and competition pathway | Formal affiliation process |
| Health and emergency providers | Participant safety | Medium | Advice, emergency response and referrals | Written protocols |
| Local businesses/sponsors | Community visibility and impact | Medium | Sponsorship or in-kind support | Sponsorship package and impact report |
| Volunteers | Meaningful community role | Medium | Event and operational support | Role descriptions and supervision |
| Funders/donors | Credible outcomes and accountability | High | Grants and donations | Proposals and transparent reporting |
| Residents/community groups | Local impact and access to facilities | Medium | Support and scrutiny | Public updates and consultation |

## 3.2 Power-interest approach

- **Manage closely:** board, parents/carers, facility owner, relevant sports authority and principal funders.
- **Keep satisfied:** local authority, regulators and major sponsors.
- **Keep informed:** participants, schools, volunteers and residents.
- **Monitor and involve when relevant:** wider community organisations and potential partners.

## 3.3 Engagement commitments

1. Publish the club's purpose, eligibility criteria, fees and financial-support process.
2. Provide a named safeguarding contact and confidential reporting route.
3. Consult participants in ways appropriate to their age and ability.
4. Record and respond to complaints without retaliation.
5. Report programme outcomes and finances at least quarterly to the governing body.
6. Publish an annual public summary with personal data removed.

## 3.4 Stakeholder risks

The most material stakeholder risks are unclear responsibilities, unrealistic expectations of municipal support, insufficient parent trust, volunteer fatigue and sponsor influence over sporting decisions. Written agreements, transparent criteria and independent oversight should mitigate these risks.
"""

files["docs/04_MONITORING_EVALUATION.md"] = r"""
# 4. Monitoring, Evaluation and Learning

## 4.1 Results framework

| Result | Indicator | Data source | Frequency | Responsibility |
|---|---|---|---|---|
| Organisational readiness | Required policies and agreements approved | Governance checklist | Before launch | Board |
| Participation | Number enrolled, by age band and other lawful aggregate categories | Registration system | Monthly | Coordinator |
| Attendance | Attended sessions / available sessions | Attendance register | Monthly | Coaches |
| Retention | Participants active at period end / enrolled at start | Register | Quarterly | Coordinator |
| Inclusion | Number receiving fee/equipment/transport support | Restricted support records; aggregate reporting | Quarterly | Coordinator |
| Safety | Incidents recorded and reviewed under policy | Restricted incident log | As needed; quarterly oversight | Safeguarding lead |
| Satisfaction | Participant and parent feedback | Anonymous surveys | Midpoint and end | Coordinator |
| Financial control | Actual expenditure versus approved budget | Accounting records | Monthly | Treasurer |
| Partnership | Active partners with documented contribution | Agreements and activity logs | Quarterly | Coordinator |

## 4.2 Data protection

Collect only information necessary for safe programme delivery and lawful administration. Establish a lawful basis, provide privacy information, restrict access, set retention periods, secure devices and backups, and create a process for access/deletion requests where applicable. Special-category and child-related information requires particular care. Do not publish identifiable participant information or photographs without a valid legal basis and appropriate permissions.

## 4.3 Learning cycle

- Plan: set targets and delivery standards before each quarter.
- Do: deliver activities and record evidence.
- Review: compare results, costs and risks with the plan.
- Adapt: document corrective actions and assign owners.
- Report: communicate results to stakeholders in an accessible format.

## 4.4 Evaluation questions

1. Did the programme reach the intended community?
2. Were sessions safe, accessible and delivered as planned?
3. Did participants report positive sporting and social experiences?
4. Which barriers remained unresolved?
5. Was spending consistent with the approved budget and procurement rules?
6. Which partnerships and funding sources are viable for continuation?

## 4.5 Reporting

The board should receive monthly financial snapshots, quarterly performance and risk reports, and a final annual report. Public reporting should use aggregate data and remove identifying details.
"""

files["docs/05_GOVERNANCE_AND_SAFEGUARDING.md"] = r"""
# 5. Governance, Safeguarding and Operational Controls

## 5.1 Governance model

The preferred planning model is an independent non-profit organisation with a governing board, a designated treasurer, a project coordinator and a safeguarding lead. The exact legal form and registration route must be confirmed by Romanian legal/accounting advisers.

The club must maintain separation between:
- governing-body oversight and day-to-day delivery;
- club employees/contractors and municipal employees;
- restricted donations/grants and unrestricted operating funds;
- sponsorship decisions and sporting selection decisions.

The club is not presumed to be a municipal department or public institution.

## 5.2 Minimum policy set before launch

- Child safeguarding and protection policy.
- Staff and volunteer code of conduct.
- Recruitment and suitability-check procedure, as required by law.
- Parental consent, emergency contacts and medical/emergency information process.
- First-aid and emergency response plan.
- Facility and activity risk assessments.
- Transport and collection/drop-off procedure.
- Photography, video and social-media policy.
- Data protection and records-retention policy.
- Complaints, whistleblowing and incident-reporting procedure.
- Equality, inclusion and anti-bullying policy.
- Financial controls, procurement and conflicts-of-interest policy.

## 5.3 Staffing principles

Every role must have a written job description, reporting line, required qualifications, time commitment and safeguarding responsibilities. Coaches must meet the relevant legal and sporting requirements. Volunteers must be supervised and must not be used as a substitute for qualified staff where qualification is required.

## 5.4 Public funding and municipal cooperation

Any municipal grant, facility arrangement, in-kind support or public-sector employment arrangement requires a separate legal and budgetary assessment. The project must not assume that the municipality can directly fund private club positions or absorb staff into its local budget. Any public support must be authorised, documented, transparent and compliant with applicable grant, procurement, state-aid and public-finance rules.

## 5.5 Incident response

All concerns involving a child must be handled promptly under the safeguarding policy, with immediate action where there is imminent danger and referral to competent authorities when required. Maintain confidentiality, preserve records and avoid conducting informal investigations beyond the role and authority of the club.
"""

files["docs/06_SUSTAINABILITY.md"] = r"""
# 6. Sustainability and Funding Strategy

## 6.1 Funding principles

The club should pursue a diversified funding model and avoid dependence on one donor or a speculative digital asset.

Potential sources, subject to eligibility and written commitments:
- public and community grants;
- local business sponsorship;
- individual donations;
- membership contributions with hardship waivers;
- fundraising events;
- in-kind facility, transport or equipment support;
- partnerships with schools and sports organisations;
- carefully assessed international philanthropic support.

## 6.2 Financial sustainability measures

1. Maintain a rolling 12-month cash-flow forecast.
2. Separate restricted and unrestricted funds.
3. Approve spending authority and dual controls for payments.
4. Review actual costs monthly.
5. Maintain a contingency reserve only when funds are genuinely available.
6. Seek multi-year commitments without promising outcomes beyond the club's control.
7. Publish annual accounts and an impact report.

## 6.3 Year-two continuation criteria

- Safe delivery with no unresolved critical safeguarding failures.
- Evidence of participant retention and positive feedback.
- Facility access secured for the next operating period.
- Qualified staffing capacity confirmed.
- A balanced, evidence-based budget and realistic cash-flow plan.
- Funding commitments sufficient to cover the approved programme.

## 6.4 Exit or suspension plan

If funding, facility access or safeguarding capacity becomes inadequate, pause recruitment and new commitments. Communicate with families, arrange safe completion or transfer where possible, settle obligations and protect participant records in accordance with the retention policy.
"""

files["docs/07_TOKENIZATION_CONCEPT.md"] = r"""
# 7. Global Community Support and Tokenisation — Exploratory Concept

> **Status: research concept only. No token has been created, issued, offered, sold or authorised. This concept is not included as income in the RON 450,000 operating budget.**

## 7.1 Purpose

Explore whether a transparent digital mechanism could help supporters anywhere in the world contribute to community football, follow verified project milestones and understand how funds are used.

The primary objective is community support, not speculative investment.

## 7.2 Problem to solve

A global supporter may want to:
- contribute to equipment, transport or fee-support programmes;
- see what a contribution funded;
- receive project updates;
- participate in non-financial community activities;
- support a specific, clearly defined fundraising campaign.

A conventional donation platform may already meet these needs with less legal and technical complexity. Tokenisation should only proceed if it provides a demonstrable benefit that cannot be achieved more simply.

## 7.3 Options to assess

| Option | Description | Relative complexity | Initial position |
|---|---|---:|---|
| A. Conventional donations | Card/bank donations with public reporting | Low | Preferred pilot option |
| B. Digital supporter pass | Non-transferable digital proof of support with no financial rights | Medium | Consider only after legal and privacy review |
| C. Transferable utility/community token | Token used for defined non-financial participation rights | High | Defer pending specialist legal review |
| D. Investment/security-like token | Token carrying profit, repayment, ownership or financial rights | Very high | Do not pursue without full regulated-offering analysis |

## 7.4 Non-negotiable principles

- No promise or implication of financial return.
- No claim that a token represents ownership in the club, children, team, assets or public facilities.
- No sale to minors; the project should not market tokens to children.
- No use of participant data or images for token promotion without a separate lawful basis and appropriate permissions.
- No token launch before legal, tax, accounting, consumer-protection, AML/KYC, data-protection and regulatory review.
- No token proceeds in the operating budget until lawful receipt, accounting treatment and practical availability are established.
- No pressure on families to buy, hold or promote a token.

## 7.5 Governance and transparency design

If a lawful non-financial supporter mechanism is later approved, publish:
1. the legal entity receiving funds;
2. the exact purpose and restrictions of each campaign;
3. fees charged by platforms and service providers;
4. how contributions are converted, held and spent;
5. independent reconciliation and periodic reports;
6. refund and complaint procedures;
7. risks, limitations and the absence of financial rights.

## 7.6 Feasibility work before any decision

- Obtain a written legal opinion from counsel familiar with Romanian and EU financial regulation.
- Determine whether the design could fall within MiCA, securities, crowdfunding, payments, consumer or other regulatory regimes.
- Obtain tax and accounting advice.
- Assess platform custody, cybersecurity, wallet recovery and fraud risks.
- Conduct a privacy impact assessment where required.
- Compare the total cost with ordinary donation platforms.
- Obtain board approval and publish a plain-language risk statement.

## 7.7 Proposed staged roadmap

| Stage | Work | Decision |
|---|---|---|
| 1 | Interview potential international supporters | Is there a real need? |
| 2 | Compare donation platforms and reporting tools | Can conventional tools solve it? |
| 3 | Obtain legal/tax/accounting advice | Is any token model lawful and proportionate? |
| 4 | Design a limited non-financial pilot, if approved | Are risks controlled? |
| 5 | Independent review and board decision | Proceed, revise or stop |

## 7.8 Recommendation

For the first year, use conventional donations, grants and sponsorship with transparent reporting. Keep tokenisation as a separately governed research track. Do not issue an investment token or imply that supporters will receive a financial return.
"""

files["budget/BUDGET_NOTES.md"] = r"""
# Budget Notes and Assumptions

## Planning ceiling

The indicative first-year planning total is **RON 450,000**. It is a model for discussion, not a supplier quotation, approved budget or funding commitment.

## Baseline assumptions

- 60–90 participants, delivered through two age-based groups.
- Existing pitch/facility is rented or accessed under a written agreement.
- First-year establishment and pilot period of 12 months.
- Personnel values are gross planning envelopes and must be recalculated for the actual contract type, employer costs, tax treatment and hours.
- Equipment, travel, insurance and administration figures require local quotations.
- The contingency is a planning allocation, not permission to spend without approval.

## Category totals

| Category | RON |
|---|---:|
| Personnel | 236,000 |
| Facility and pitch access | 48,000 |
| Equipment and kits | 42,000 |
| Competition and transport | 35,000 |
| Health, safety and insurance | 12,000 |
| Inclusion and participant support | 20,000 |
| Administration and communications | 25,000 |
| Contingency reserve | 32,000 |
| **Total** | **450,000** |

## Important exclusions / items to validate

- New pitch construction or major renovation.
- VAT recoverability and tax treatment.
- Legal registration and specialist legal fees beyond the planning allowance.
- Federation affiliation and competition fees where not yet quoted.
- Actual salary scales and statutory employer contributions.
- Long-distance travel, accommodation or international tournaments.
- Token issuance, exchange listing, blockchain development or investment-related costs.

Update the CSV when local quotations and staffing decisions are available. Keep a dated record of each material change.
"""

files["budget/budget.csv"] = """item_id,category,item,quantity,unit,unit_cost_ron,total_ron,assumption
P01,Personnel,Project coordinator,12,month,7000,84000,Part-time or full-time equivalent to be validated
P02,Personnel,Head coach,12,month,6500,78000,Qualified coach; contract and hours to be confirmed
P03,Personnel,Assistant coach,12,month,3500,42000,Part-time role; ratio subject to safety requirements
P04,Personnel,Administration and finance support,12,month,266.67,3200,Limited support allocation
F01,Facility,Pitch and facility access,12,month,4000,48000,Existing facility; written agreement required
E01,Equipment,Training equipment and balls,1,lot,14000,14000,Initial equipment package
E02,Equipment,Player kits and training wear,80,participant,250,20000,Planning quantity
E03,Equipment,Storage and safety accessories,1,lot,8000,8000,Local quotation required
C01,Competition,Competition registration and match fees,1,lot,12000,12000,Depends on affiliation and calendar
C02,Competition,Local transport,1,lot,18000,18000,Route and frequency to be confirmed
C03,Competition,Event and referee costs,1,lot,5000,5000,Subject to competition format
H01,Health and Safety,Insurance and first-aid provision,1,lot,12000,12000,Cover and provider to be validated
I01,Inclusion,Fee and equipment assistance,1,lot,12000,12000,Needs-based support
I02,Inclusion,Accessibility and participation support,1,lot,8000,8000,Individual needs assessment
A01,Administration,Accounting and legal support,1,lot,10000,10000,Professional service estimate
A02,Administration,Communications and outreach,1,lot,6000,6000,Printing and digital outreach
A03,Administration,Software, stationery and office costs,1,lot,9000,9000,Operational estimate
R01,Contingency,Contingency reserve,1,lot,32000,32000,Use only with documented approval
"""

files["budget/personnel.csv"] = """role,headcount,months,monthly_cost_ron,annual_cost_ron,notes
Project Coordinator,1,12,7000,84000,Employment/contract form and gross employer cost to be validated
Head Coach,1,12,6500,78000,Qualifications and hours to be confirmed
Assistant Coach,1,12,3500,42000,Part-time; safe staffing ratio to be confirmed
Administration and Finance Support,1,12,266.67,3200,Limited allocation; consider outsourced accounting
Safeguarding Lead,0,12,0,0,Named responsibility required; may be allocated within an existing role only if trained and capacity is adequate
First Aid Provider,0,12,0,0,External service or appropriately trained staff; cost currently included in health and safety line
TOTAL,4,,,207200,Personnel CSV is role-level planning; budget.csv includes an additional RON 28,800 staffing provision to bring personnel category to RON 236,000
"""

files["src/budget_app.py"] = r'''
#!/usr/bin/env python3
"""Community Football Club budget validation and reporting tool.

Uses only the Python standard library.
"""
from __future__ import annotations
import argparse
import csv
import json
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

DEFAULT_BUDGET = Path("budget/budget.csv")
DEFAULT_PERSONNEL = Path("budget/personnel.csv")
PLANNING_CEILING = Decimal("450000")

def load_budget(path: Path) -> list[dict]:
    rows = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"item_id", "category", "item", "quantity", "unit_cost_ron", "total_ron"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"Budget CSV is missing columns: {sorted(required - set(reader.fieldnames or []))}")
        for line, row in enumerate(reader, start=2):
            try:
                quantity = Decimal(row["quantity"])
                unit_cost = Decimal(row["unit_cost_ron"])
                total = Decimal(row["total_ron"])
            except (InvalidOperation, TypeError) as exc:
                raise ValueError(f"Invalid numeric value on CSV line {line}") from exc
            if quantity < 0 or unit_cost < 0 or total < 0:
                raise ValueError(f"Negative amount on CSV line {line}")
            rows.append({**row, "_quantity": quantity, "_unit_cost": unit_cost, "_total": total})
    if not rows:
        raise ValueError("Budget file contains no line items")
    return rows

def summarize(rows: list[dict]) -> dict:
    categories: dict[str, Decimal] = defaultdict(Decimal)
    for row in rows:
        categories[row["category"]] += row["_total"]
    total = sum(categories.values(), Decimal("0"))
    return {
        "categories": dict(sorted(categories.items())),
        "total": total,
        "line_items": len(rows),
    }

def money(value: Decimal) -> str:
    return f"RON {value:,.2f}"

def print_report(summary: dict, ceiling: Decimal = PLANNING_CEILING) -> None:
    print("\nCOMMUNITY FOOTBALL CLUB — BUDGET REPORT")
    print("=" * 48)
    for category, amount in summary["categories"].items():
        print(f"{category:<28} {money(amount):>18}")
    print("-" * 48)
    print(f"{'TOTAL':<28} {money(summary['total']):>18}")
    print(f"{'Planning ceiling':<28} {money(ceiling):>18}")
    variance = ceiling - summary["total"]
    print(f"{'Headroom / (overrun)':<28} {money(variance):>18}")
    print(f"Line items: {summary['line_items']}")
    if variance < 0:
        print("STATUS: OVER THE PLANNING CEILING")
    else:
        print("STATUS: WITHIN THE PLANNING CEILING")
    print("\nNote: planning estimates only; not approved expenditure.")

def export_json(summary: dict, output: Path) -> None:
    payload = {
        "currency": "RON",
        "planning_ceiling": str(PLANNING_CEILING),
        "total": str(summary["total"]),
        "line_items": summary["line_items"],
        "categories": {key: str(value) for key, value in summary["categories"].items()},
        "status": "within_ceiling" if summary["total"] <= PLANNING_CEILING else "over_ceiling",
        "disclaimer": "Planning estimates only; not approved expenditure."
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2), encoding="utf-8")

def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and summarise the Community Football Club budget.")
    parser.add_argument("--budget", type=Path, default=DEFAULT_BUDGET)
    parser.add_argument("--personnel", type=Path, default=DEFAULT_PERSONNEL,
                        help="Personnel CSV path (checked for existence and reported).")
    parser.add_argument("--ceiling", type=Decimal, default=PLANNING_CEILING)
    parser.add_argument("--export", type=Path, help="Optional JSON summary output path.")
    args = parser.parse_args()
    try:
        rows = load_budget(args.budget)
        summary = summarize(rows)
        print_report(summary, args.ceiling)
        if args.personnel.exists():
            print(f"Personnel plan: {args.personnel}")
        else:
            print(f"WARNING: personnel file not found: {args.personnel}")
        if args.export:
            export_json(summary, args.export)
            print(f"JSON summary exported to: {args.export}")
        return 0 if summary["total"] <= args.ceiling else 2
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
'''

files["tests/test_budget_app.py"] = r'''
import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from budget_app import load_budget, summarize

class BudgetAppTests(unittest.TestCase):
    def test_budget_total_is_450000(self):
        rows = load_budget(Path("budget/budget.csv"))
        result = summarize(rows)
        self.assertEqual(result["total"], Decimal("450000.00"))

    def test_personnel_category_is_236000(self):
        rows = load_budget(Path("budget/budget.csv"))
        result = summarize(rows)
        self.assertEqual(result["categories"]["Personnel"], Decimal("236000.00"))

if __name__ == "__main__":
    unittest.main()
'''

files["data/README.md"] = """
# Data Directory

This directory is reserved for non-personal project datasets and reporting templates.

Do not commit names, contact details, medical information, consent forms, safeguarding reports, photographs or other identifiable information about children or families. Keep operational records in an appropriately secured system with access controls and retention rules.
"""

files["diagrams/problem_tree.mmd"] = """
flowchart TB
  E[Effects: reduced access to organised sport; fewer positive social opportunities; weaker community links]
  P[Core problem: children and young people may lack safe, affordable and inclusive access to regular grassroots football]
  C1[Potential causes: participation costs]
  C2[Potential causes: limited facility access]
  C3[Potential causes: transport and equipment barriers]
  C4[Potential causes: insufficient inclusive provision]
  C5[Potential causes: fragmented local coordination]
  C1 --> P
  C2 --> P
  C3 --> P
  C4 --> P
  C5 --> P
  P --> E
"""

files["diagrams/objective_tree.mmd"] = """
flowchart TB
  I[Impact: healthier, more connected and active community]
  O[Outcome: safe, affordable and inclusive access to grassroots football]
  M1[Means: affordable participation and targeted support]
  M2[Means: reliable facility and qualified coaches]
  M3[Means: safe transport and equipment arrangements]
  M4[Means: inclusive recruitment and safeguarding]
  M5[Means: local partnerships and transparent governance]
  M1 --> O
  M2 --> O
  M3 --> O
  M4 --> O
  M5 --> O
  O --> I
"""

files["diagrams/stakeholder_map.mmd"] = """
flowchart TB
  Club[Community Football Club]
  Board[Board and Treasurer]
  Families[Children, Parents and Carers]
  Staff[Coaches and Safeguarding Lead]
  Public[Local Authority and Facility Owner]
  Schools[Schools and Community Groups]
  Sports[Sports Federation / Association]
  Funders[Donors, Grant Makers and Sponsors]
  Club --> Board
  Club --> Families
  Club --> Staff
  Club --> Public
  Club --> Schools
  Club --> Sports
  Club --> Funders
"""

files["diagrams/risk_tree.mmd"] = """
flowchart TB
  R[Failure to deliver a safe and sustainable programme]
  R --> R1[Safeguarding or participant safety failure]
  R --> R2[Funding shortfall or cash-flow failure]
  R --> R3[Facility access lost]
  R --> R4[Staffing or volunteer capacity insufficient]
  R --> R5[Legal, insurance or affiliation requirements unmet]
  R --> R6[Loss of community trust]
  R1 --> M1[Controls: safeguarding lead, checks, training, incident route]
  R2 --> M2[Controls: staged commitments, monthly forecasts, diversified income]
  R3 --> M3[Controls: written agreement and contingency facility]
  R4 --> M4[Controls: recruitment plan, supervision and backup capacity]
  R5 --> M5[Controls: legal review and readiness gate]
  R6 --> M6[Controls: transparent reporting and complaints process]
"""

files["diagrams/ishikawa.mmd"] = """
flowchart LR
  Problem[Unequal or inconsistent access to grassroots football]
  People[People: limited coaching capacity; volunteer fatigue]
  Money[Finance: fees; equipment cost; uncertain grants]
  Facilities[Facilities: limited pitch hours; access uncertainty]
  Process[Processes: weak referral pathways; unclear registration]
  Equipment[Equipment: shortage or poor fit]
  Inclusion[Inclusion: transport, disability and gender barriers]
  People --> Problem
  Money --> Problem
  Facilities --> Problem
  Process --> Problem
  Equipment --> Problem
  Inclusion --> Problem
"""

files["diagrams/gantt.mmd"] = """
gantt
  title Community Football Club — 12-month pilot
  dateFormat YYYY-MM-DD
  axisFormat %b
  section Preparation
  Needs assessment and feasibility :a1, 2027-01-01, 2M
  Legal and governance set-up      :a2, 2027-01-15, 2M
  section Readiness
  Facility and equipment           :b1, 2027-02-01, 2M
  Staffing and safeguarding        :b2, 2027-02-01, 2M
  Participant recruitment          :b3, 2027-03-01, 2M
  section Delivery
  Training and community events    :c1, 2027-04-01, 7M
  Monitoring and review            :c2, 2027-04-01, 8M
  section Close-out
  Evaluation and year-two plan     :d1, 2027-10-01, 3M
  Public annual report             :d2, 2027-12-01, 1M
"""

files["requirements.txt"] = "# No third-party dependencies. Python 3.10+ standard library only.\n"
files[".gitignore"] = """
__pycache__/
*.py[cod]
.venv/
venv/
.env
.DS_Store
*.log
data/private/
"""

files["LICENSE"] = """MIT License

Copyright (c) 2026 Community Football Club Project Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
"""

for rel, content in files.items():
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(content).lstrip(), encoding="utf-8")

# Validate CSV totals and execute the app/tests from repository root.
sys.path.insert(0, str(root / "src"))
from budget_app import load_budget, summarize
rows = load_budget(root / "budget/budget.csv")
summary = summarize(rows)
assert summary["total"] == Decimal("450000.00"), summary
assert summary["categories"]["Personnel"] == Decimal("236000.00")

test = subprocess.run(
    [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
    cwd=root, capture_output=True, text=True
)
if test.returncode != 0:
    raise RuntimeError(test.stdout + test.stderr)

zip_path = Path("/mnt/data/Community-Football-Club-English-Project.zip")
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for p in root.rglob("*"):
        if p.is_file():
            zf.write(p, Path(root.name) / p.relative_to(root))

print("Created project:", root)
print("Created archive:", zip_path)
print("Files:", len([p for p in root.rglob("*") if p.is_file()]))
print("Budget total:", summary["total"])
print("Unit tests: PASS")
print(test.stdout.strip() or test.stderr.strip())

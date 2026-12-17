# Source map - learn-data-product-owner-with-phoebe

Internal. Approved skeleton 2026-12-17, bucket `ship`. Module owner track a1-a10, Product owner track b1-b10.
Audience: data analysts and data scientists growing into module owner, then product owner. No code needed.

## 1. The one-line promise

Each learner adopts one of twelve modules, takes it from idea to running product, then learns to run all
twelve as one product. Every session ends in a real document. Gate 1 (a10): module review. Gate 2 (b10):
defend the roadmap and one "no" to a big client.

## 2. Seams: link, never reteach (absolute URLs, base https://phoebefu6.github.io/)

| Subject | Owner | This course keeps |
|---|---|---|
| The job under a request, cutting scope, saying no | learn-product-thinking-with-phoebe | applying it to one module |
| User story and spec writing craft | learn-requirements-specs-with-phoebe | the story map across roles for one module (a4) |
| Visual design, contrast, research craft | learn-product-design-with-phoebe | three screens and their states (a8) |
| Choosing an architecture, failure design | learn-system-design-with-phoebe | one module's boundary and contract (a6), the platform blueprint (b2) |
| Tracking plan, activation, defining active | learn-product-analytics-with-phoebe | behaviour ACROSS modules and client accounts (b4) |
| TAM, SAM, SOM methods | learn-market-sizing-with-phoebe | the enter / wait / decline memo (b3) |
| Pricing data itself, data product P&L | learn-data-monetisation-with-phoebe | packaging a software product of modules (b7) |
| One-page marketing plan, funnel | learn-marketing-with-phoebe | the launch kit for one release (b7) |
| Workshop and course design | learn-course-design-with-phoebe | the customer training kit (b8) |
| Adoption inside a company | learn-change-management-with-phoebe | client champions (b8) |
| Changelogs, API versioning | learn-api-docs-changelogs-with-phoebe | release gates and retirement notice (a9, b9) |
| Catalogue of data products | learn-data-product-with-phoebe | none, prerequisite tour |
| Portfolio of projects, RACI, budget | learn-data-pmo-with-phoebe | none |

## 3. The constructed case (say "constructed" where it first appears on every page)

**Lanternworks** is a constructed software company selling one connected data platform to other companies.
12 current clients worth 1,040k a year in total (currency unnamed; write "540k a year"). 6 next clients
in the sales pipeline. **Smart alerts** is the running module in track 1: first version used by 5 clients,
redesigned during the track, 8 clients can use the redesign. Never name people; say "the module owner",
"the data engineer". Use they/them if a pronoun is needed.

The 12 modules: Data infra, Pipelines, Access control, Logs, Analytics, LLM models, BI, Smart alerts,
ML studio, Data app dev, Reporting, AI app dev. One plain line each:
Data infra = storage and compute the rest runs on. Pipelines = move and clean data on a schedule. Access
control = who may see and do what. Logs = a record of what happened. Analytics = shared tables and metric
definitions. LLM models = language models offered safely through one door. BI = interactive dashboards.
Smart alerts = tell the right person when something needs action. ML studio = build, test and track
prediction models. Data app dev = small apps on top of data. Reporting = fixed reports sent on a schedule.
AI app dev = assistants and apps built on the LLM models.

Clients (worth per year, k): Grocer 60, Bank 240, Clinic group 70, Haulier 45, Hotel chain 65, Fashion
retailer 55, Energy firm 90, Insurer 110, Telecom 95, School network 30, Airline 100, Manufacturer 80.
Next clients: Pharmacy chain, Property firm, Port operator, Food delivery, University, Public agency.

### 3a. The module fit bench (a7) - canon, computed, Python = browser on 110 values

Ten needs: how people sign in, where data must stay, screen language, where the data comes from, where
alerts go, who may do what, sign-off before an alert goes live, how long history is kept, the client's own
look, what counts as unusual. Four answers per need: Fixed, Setting, Add-on, Decline.
Limits: build 34 weeks, upkeep 9 weeks a year, 1 test night (1,200 combinations), 4 weeks median go-live.

| Starting design | Clients now /12 | Next clients /6 | Build | Upkeep/yr | Combinations | Nights | Go-live (median) | Inside limits |
|---|---|---|---|---|---|---|---|---|
| Everything fixed | 0 | 0 | 16 | 4.5 | 1 | 1 | no client | no, serves nobody |
| Yes to everyone, in custom code | 0 by the module, 12 via 45 one-client pieces | 0 | 151 | 94.5 | 1 | 1 | 15 | no |
| Everything is a setting | 12 | 2 | 39.25 | 9.75 | 82,944 | 70 | 1 | no |
| Everything is an add-on | 12 | 6 | 56 | 17 | 1 | 1 | 26.5 | no |
| Sorted need by need | 8 | 4 | 33.25 | 8.75 | 1,152 | 1 | 4 | yes, 540k of 1,040k |

Sorted design: login, region, channel, approval, retention, logic = setting; language, roles = fixed;
source = add-on; own look = decline. Not served: Bank (roles, look), Fashion retailer (look), Insurer (roles),
Telecom (language), Food delivery (channel), Public agency (login, roles).
Searching all 1,048,576 designs: 7,233 fit the limits, the best serve 9 of 12 today and 4 of the next 6, and exactly
3 designs do it. The move: change sign-off from Setting to Fixed (still 8 clients, build drops 33.25 to 31.75),
then spend the 1.5 weeks on ONE of: own look = Fixed (adds Fashion retailer, 595k), roles = Setting (adds
Insurer, 650k, the most), language = Setting (adds Telecom, 635k). All three leave the Bank, the biggest
client, out. Check mode (identical needs): a design that declines nothing serves 18 of 18; the sorted design
serves 0 because it declines the look everyone now needs.
Lesson in DS words: "everything is a setting" fits the 12 known clients perfectly and serves 2 of 6 new ones; it
overfits. Add-ons generalise but cost build time and slow every start.

### 3b. Other computed canon (`materials/canon-case.json` from `canon_case.py`; use exactly)

**a2 ideas** (people per quarter, impact, confidence, person-months, RICE): Say what to do next in the alert
400, 2, 80%, 1 = 640 · Mute until a date 250, 1, 80%, 0.5 = 400 · Group repeat alerts into one 400, 2, 80%, 2 = 320 ·
Choose the channel per alert 300, 1, 100%, 1 = 300 · Weekly alert digest 300, 0.5, 80%, 1 = 120 · Sign-off before an alert
goes live 60, 2, 80%, 1 = 96 · Alert on seasonal patterns 180, 2, 50%, 3 = 60 · Plain-language alert setup 120, 3, 50%,
4 = 45 · Phone app for alerts 350, 1, 50%, 6 = 29.2 · Custom sound per client 40, 0.25, 50%, 1 = 5.

**a3 first version, 30 days, 5 clients:** 4,200 alerts sent, 1,302 opened (31%), 378 acted on (9%). Five interviews:
4 of 5 had muted at least one alert channel; 3 of 5 said they did not know what to do next; 1 of 5 asked for a
phone app. **a10 after the redesign, 30 days, 8 clients:** 1,850 sent, 1,073 opened (58%), 407 acted on (22%). Fewer
alerts, more action. It is a before and after with more clients in the second period, so it is not proof of
cause: say so.

**b1 edges** (needed first -> module): Data infra -> Pipelines, Access control, Logs; Pipelines -> Analytics; Access
control -> Analytics, LLM models, Data app dev; Logs -> Smart alerts, LLM models; Analytics -> BI, Smart alerts, ML
studio, Data app dev; BI -> Reporting; LLM models -> AI app dev. Waves: 0 Data infra · 1 Pipelines, Access control,
Logs · 2 Analytics, LLM models · 3 BI, Smart alerts, ML studio, Data app dev, AI app dev · 4 Reporting. Modules that
stop if this one stops: Data infra 11, Access control 8, Pipelines 6, Analytics 5, Logs 3, LLM models 1, BI 1, rest 0.

**b3 markets** (buyers, price k/yr, share assumed, clients, revenue k/yr): Hospital groups in current countries 140, 70,
5%, 7, 490 · Retailers in Japan 900, 60, 1%, 9, 540 · Public agencies in Singapore 60, 120, 5%, 3, 360. Gaps from a7:
Japan needs Japanese screens and a Japan data region (neither exists); agencies need smart card sign-in and
custom roles; hospitals fit the sorted design (the Clinic group already does). Decision: enter hospitals,
wait on Japan, decline agencies for now. The biggest number is not the pick.

**b4** modules used (renewed?): Grocer 8 y, Bank 9 y, Clinic group 7 y, Haulier 6 no, Hotel chain 8 y, Fashion retailer 6 y,
Energy firm 10 y, Insurer 10 y, Telecom 8 no, School network 6 no, Airline 10 y, Manufacturer 8 y. Seven or more modules: 8 of 9
renewed. Fewer than seven: 1 of 3. Twelve accounts is tiny, and satisfied clients may simply adopt more: never
claim modules cause renewal. Clients per module: Data infra, Pipelines, Access control, Logs, Analytics 12; BI 10; Smart
alerts 8; Reporting 8; ML studio 4; Data app dev 3; LLM models 2; AI app dev 1.

**b5 pool** (value 1-10, team-weeks, clients asking or touched, worth k, needs): Custom roles 8, 12, 2, 350 · Client
theme for the Bank 2, 8, 1, 240 · Usage metering 7, 10, 12, 1040 · Japanese screens 3, 9, 0, 0 · Alert digest 4, 4, 8, 540 ·
Report scheduler 6, 8, 8, 840 · Model registry 5, 10, 4, 540 · LLM spend limits 6, 6, 2, 350, needs Usage metering · Admin
audit export 7, 6, 12, 1040 · Self-serve setup 9, 14, 12, 1040 · Pay-by-use plan 8, 8, 12, 1040, needs Usage metering ·
Phone app 4, 20, 8, 540. Value scores are the product team's constructed judgement.

**b6** capacity 48 team-weeks a quarter, pool totals 115. Four ways to choose: loudest client first = Client theme, Phone
app, Custom roles, Alert digest: value 18, 44 weeks · highest value first = Self-serve setup, Custom roles, Usage metering,
Admin audit export, LLM spend limits: value 37, 48 weeks · best value per week first = Admin audit export, Alert digest,
Report scheduler, Usage metering, Custom roles, Client theme: value 34, 48 weeks · checking every workable set (742 of
them) = Usage metering, Alert digest, LLM spend limits, Admin audit export, Self-serve setup, Pay-by-use plan: value 41,
48 weeks, the only set that reaches 41. Usage metering looks average alone and unlocks two others.

**b9** (clients, upkeep weeks/yr, weeks per client, decision): Data infra 12, 20, 1.67, Hold · Pipelines 12, 18, 1.5, Hold ·
Access control 12, 10, 0.83, Grow · Logs 12, 8, 0.67, Hold · Analytics 12, 12, 1.0, Grow · LLM models 2, 14, 7.0, Launch · BI 10,
10, 1.0, Hold · Smart alerts 8, 8.75, 1.09, Grow · ML studio 4, 16, 4.0, Grow · Data app dev 3, 12, 4.0, Launch · Reporting 8, 14,
1.75, Retire as a separate module, move into BI · AI app dev 1, 15, 15.0, Launch. Total upkeep 157.75 weeks a year.

### 3c. Small constructed details fixed by finished sessions (match, do not contradict)

- a9: rollout 2, then 5, then 8 clients. Beta passes when 15% of alerts are acted on in 14 days.
- a4: an alert arrives within 5 minutes; data older than 2 hours is marked late. "Mute until a date" and sign-off sit below the first
  slice.
- a10: data on time 28 of 30 days against a goal of 29; 11 support questions; Gate 1 pass mark 6 of 8 with no zero. Gate 1 pack
  is ten documents, one per module owner session.
- b2: the Bank has its own storage, the other 11 clients share. Three different sign-ins today. The same 3 roles for every
  client. Yearly cost to serve (k): School network 27 of 30, Manufacturer 24 of 80, Airline 38 of 100.

- b6: 8 teams by 13 weeks = 104 team-weeks; upkeep 39.5, holidays and sick days 10, support 6.5, leaving 48. Next: Custom roles,
  Report scheduler (first decide where reports live, see b9), Model registry. Later: Phone app, Japanese screens. Not planned: Client theme.
- b7: Start (core plus BI or Smart alerts, 3 clients), Grow (core plus BI, Smart alerts, Reporting, 5), Full (all 12, 4).

- b4: three clients have said they will not renew; their contracts are still running, so all 12 are current clients. First value at
  week 5 (Manufacturer) and week 11 (Haulier), both live at the end of week 4.
- b5: 8 ideas are client requests; 4 are the product team's own (usage metering, self-serve setup, pay-by-use, Japanese screens).

## 4. Verified facts (read at source 2026-12-17; quote only these words)

| id | Source | Usable words |
|---|---|---|
| SG | Scrum Guide, November 2020, scrumguides.org | Product Owner "is accountable for maximizing the value of the product resulting from the work of the Scrum Team" · "is one person, not a committee" · "may delegate the responsibility to others. Regardless, the Product Owner remains accountable" · "the entire organization must respect their decisions" |
| GDS | GOV.UK Service Manual phases (2016, updated 2019-2021; retiring page updated August 2025) | discovery: "You should not start building your service in discovery." · finished "when you've decided whether or not you want to move on to alpha" · alpha: "try out different solutions to the problems you learnt about during discovery" · beta: "take your best idea from alpha and start building it for real", private then public · live: "supporting the service in a sustainable way, and continuing to iterate" · retire "if you find out users do not need it anymore" |
| GDS-US | GOV.UK Writing user stories (2016) | "As a", "I need/want/expect to", "So that" · "it's done when" · acceptance criteria are "a list of outcomes that you use as a checklist" |
| NN5 | Nielsen, NN/g, March 2000 | "The best results come from testing no more than 5 users and running as many small tests as you can afford" · 85% of problems after five, built on an average find rate of 31% per user · test more with "several highly distinct groups of users". Contested: the 31% is an average, not a law |
| DM | Dehghani, martinfowler.com, 3 December 2020 | data "must be treated as a product", "the consumers of that data should be treated as customers" · names a "domain data product owner" |
| AWS-T | AWS SaaS Lens, silo, pool and bridge | silo: "tenants are provided dedicated resources" · pool: "tenants share resources" · bridge is a mix |
| AWS-I | AWS SaaS Architecture Fundamentals (marked historical reference) | "a user could be authenticated and authorized, and still access the resources of another tenant" |
| AZ-T | Microsoft Azure Architecture Center, tenancy models, updated November 2026 | "Instead of viewing isolation as a discrete property, consider it a spectrum" · "Avoid creating permanent product forks for individual hosting models" |
| AZ-M | Azure, measure consumption, updated October 2026 | "You need to measure the actual cost to serve each tenant" |
| SV | semver.org 2.0.0 | MAJOR "when you make incompatible API changes" · MINOR "in a backward compatible manner" · PATCH "backward compatible bug fixes" · "there should be at least one minor release that contains the deprecation" before removal |
| FT | Hodgson, martinfowler.com, Feature Toggles, October 2017 | release, experiment, ops and permissioning toggles · "we should also aim to constrain the number of toggles in our system" |
| NI | NIST ACTS project page, updated June 2026 | "most software bugs and failures are caused by one or two parameters" · interactions "of only a few variables (1 to 6)" |
| ODCS | Open Data Contract Standard, Bitol | sections include Schema, Data Quality, Support & Communication Channels, Pricing, Team, Roles, Service-Level Agreement |
| RICE | McBride, Intercom, January 2018 | reach, impact (3, 2, 1, 0.5, 0.25), confidence (100%, 80%, 50%), effort in person-months; effort "divides the total impact" · "RICE scores shouldn't be used as a hard and fast rule" |
| NNL | Bastow, ProdPad, October 2022 | "Timeline roadmaps insist on deadlines" · "due dates are a distraction". An opinion from the format's inventor, whose company sells roadmap software; clients with contracts may still need dates: teach both |
| OST | Torres, Product Talk, December 2023 | opportunity = "an unmet customer need, pain point, or desire" |
| PRFAQ | Bryar and Carr on aboutamazon.com, February 2021 | start by "defining the customer experience, then iteratively work backwards from that point" · press release "always less than one page" · not worth building if not "meaningfully better" |
| SBA | US Small Business Administration, market research page | "How many similar options are already available to consumers?" · "What do potential customers pay for these alternatives?" · existing sources "can save you a lot of time and energy" |
| SLO | Google SRE book, chapter 4 (2017) | SLO: "a target value or range of values for a service level" · "Start by thinking about (or finding out!) what your users care about, not what you can measure" |
| SRE6 | Google SRE book, chapter 6 (2017) | "Every page should be actionable." · "Can I take action in response to this alert?" |
| GC | Google Cloud Terms of Service, section 1.4(e) | "Google will notify Customer at least 12 months before" discontinuing a service, with exceptions |
| KP | Kirkpatrick Partners | four levels: Reaction, Learning, Behavior, Results |
| DX | Diataxis, start here | tutorial "is a lesson" · how-to guide "addresses a real-world goal or problem" · reference "technical description" · explanation "context and background" |
| WC | W3C WCAG 2.2, contrast minimum | 4.5:1 for text, 3:1 for large text |
| NNH | Nielsen heuristics, 1994, reviewed January 2024 | "The design should always keep users informed about what is going on" |
| NNE | Kaplan, NN/g, September 2021 | "Do not default to totally empty states." · communicate status, give learning cues, give direct pathways |
| NNJ | Wang and Gibbons, NN/g, Journey Mapping 101 | "a visualization of the process that a person goes through in order to accomplish a goal" · actor, scenario and expectations, phases, actions mindsets and emotions, opportunities |
| RB | NIST RBAC project (archived) | "Each user is assigned one or more roles, and each role is assigned one or more privileges" |
| LP | NIST glossary, least privilege | "the minimum necessary to accomplish assigned tasks" |
| SM | Open Practice Library, story mapping (2017) | made popular by Jeff Patton in 2008; the backlog is sliced into releases |

Product life cycle: Levitt's 1965 HBR article exists and was opened, but its stages were NOT readable. Never attribute
stage names to it. The four decisions launch, grow, hold, retire are our own working labels.

## 5. Not covered, on purpose

Code, cloud set-up, visual design craft, statistics of experiments, contract law, tax, hiring. Company titles differ: module
owner is a working role name here, not an industry standard. No salary or career-outcome claims.

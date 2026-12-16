# PulpCon 2026 Planning

* Comitee:
    * Coordination (1-3): Pedro, Grant
    * Assistant: Grant
    * Presenter (1): Grant
    * Recorder (1): Andrew
* Timeline
    * ~~2026-07-27 - Poll core members avalability
    * ~~2026-07-31 - Decide on the conference week
    * ~~2026-08-03 - Open CfP~~
    * ~~2026-09-XX - Still open~~
    * ~~2026-10-05 - Close CfP~~
    * ~~2026-10-19 - Publish Official Schedule~~
    * 2026-11-09 - PulpCon 2026
* Constraints:
    * ~2 months for community to submit CfP (and organizers to nag them)
    * ~1 month for submitters to prepare presentations
    * ~1 month for organizers to prepare scheduling, documents and invitations

Before CfP is open
------------------

* Decide on the date (week of +-november)
    * Confirm holidays/events
    * Official poll: https://discourse.pulpproject.org/t/pulpcon-2026-weeks-election/2333
    * 2nd week
* Review last year survey
    * TODO: where is it?
* Can we send swag to community members who submit talks?

While CfP is open
-----------------

* Brainstorm and curate project acomplishments, ideas, etc
    * Document below in [Ideas](#ideas)
* Encourage submitters
    * Contact various community members (see #reference)
    * Advertise in various liason/integration meetings
    * Weekly Pulp Team members to add to CfP
    * Update discourse pinned message
    * pulpproject.org banner
* Pre-close announcements (-2 weeks and -1 week)
    * matrix, slack and discourse

After CfP is closed
-------------------

* Overview
    * Plan schedule based on CfP responses (see draft in [scratchpad](#Scheduling) section)
    * Build a public hackmd: [2025 hackmd schedule]
        * Lighting talks
        * Build a welcome screen: [2024 welcome slides]
    * Communicate schedule to external community
* Post Schedule Publish Advertisment:
    - [x] Discourse Post: https://discourse.pulpproject.org/t/virtual-pulpcon-2026-final-schedule/2517
    - [x] Add Announce Bar on pulp-docs with schedule link
    - [x] Matrix Channel: pulp
    - [x] Slack Channel: pulp, hosted, satellite, aap
    - [ ] Schedule-link in invites (??)
* Artifacts
    - [x] schedule: https://hackmd.io/@pulp/pulpcon_2026_schedule
    - [x] welcome deck: https://hackmd.io/@pulp/pulpcon_2026_welcome
    - [x] gmeet link: https://meet.google.com/ygs-dioj-wsb
    - [x] youtube playlist: https://youtube.com/playlist?list=PLKqONcOjatnQ&si=8LkiwgfBcqYxn50M
    - [x] google forms: https://forms.gle/t3DbyFm8Sk6DC7nU7

Week of PulpCon
---------------

* Presenter:
    * Welcome to each day
    * Introduce and time-stop presenters
    * Mediate discussions, QA, etc
    * Remember about survey at the end
* Recorder:
    * Start recording for each section (ask for permission before?)
    * Upload recordings to YouTube channel
* Coordinator:
    * Try to get the slides links for presentations
    * Small daily summary post in discourse. E.g:
    * https://discourse.pulpproject.org/t/pulpcon-2023-day-2/1028

After PulpCon
-------------

* Make sure all videos are uploaded
* Remove advertisment
    - [ ] Remove pinned discourse post
    - [ ] Remove pinned matrix post
    - [ ] Remove pulpproject.org banner
* Publish "Thank you post" with survey link

Scratchpad
-----


### Scheduling

Each conference session usually takes place between 09:00am and 12:00pm GMT-5 (US ET).
This results in 6 slots of 30m each.
A talk uses either 1 or 2 slots.

1. 09:00 09:30
2. 09:30 10:00
3. 10:00 10:30
4. 10:30 11:00
5. 11:00 11:30
6. 11:30 12:00

The scheduling proposals follow the columns:
`(#slots categories speaker title)`

#### v2

```
Day 1 — What's new!
1  --- usr  Andrew    Pulp 2026 Overview
1  --- usr  Aliaksei  Welcome, PulpRust!
1  --- usr  Jitka     What Is New in Pulp Python
1  --- usr  Gerrod    What is New in Pulp Container
2  --- usr  Grant     API /v4/ is here! Where's Pulp 4?!?

Day 2 — Integrations and extensions
1  dev usr  Ian       What's new in Katello for 2026 and beyond?
1  --- usr  Samir     Backup and Restore Foreman with Pulp DB and Content
2  dev ---  Odilon    Foreman now runs with containers, what about pulp?
2  dev usr  Cheng     Scheduling Tasks with Pulp_Workflow!

Day 3 — Running and managing Pulp
1  dev usr  Josef     Lessons learned: How we replaced SonaType Nexus with Pulp at Breuninger
2  --- usr  Brian     Running the world's largest Pulp: scale, architecture, and what breaks next
1  --- usr  Justin    Tools to help visualize and manage a pulp environment
1  --- usr  Dennis    How Maven Artifacts Broke Pulp
1  --- ---  ---       Lighting Talks

Day 4 — Life, the Universe and Everything
1  dev ---  Matthias  ruff, uv - a bit of Rust you can trust
1  dev ---  Daniel    Using Rust (Python extensions) in Pulp - Pysequoia, rpm-rs and others
1  dev usr  Pedro     Pulp Governance: Past, Present and Future
3  --- ---  ---       Lighting Talks / Parking Lot
```

#### v1

```
Day 1 — What's new!
1  --- usr  Andrew    Pulp 2026 Overview
1  --- usr  Aliaksei  Welcome, PulpRust!
1  --- usr  Jitka     What Is New in Pulp Python
1  --- usr  Gerrod    What is New in Pulp Container
2  --- usr  Grant     API /v4/ is here! Where's Pulp 4?!?

Day 2 — Development and integration
1  dev usr  Ian       What's new in Katello for 2026 and beyond?
1  --- usr  Samir     Backup and Restore Foreman with Pulp DB and Content
2  dev ---  Odilon    Foreman now runs with containers, what about pulp?
1  dev ---  Matthias  ruff, uv - a bit of Rust you can trust
1  dev ---  Daniel    Using Rust (Python extensions) in Pulp - Pysequoia, rpm-rs and others

Day 3 — Running and managing Pulp
1  dev usr  Josef     Lessons learned: How we replaced SonaType Nexus with Pulp at Breuninger
2  --- usr  Brian     Running the world's largest Pulp: scale, architecture, and what breaks next
1  --- usr  Justin    Tools to help visualize and manage a pulp environment
2  dev usr  Cheng     Scheduling Tasks with Pulp_Workflow!
```

### Timezones

* PST: 06:00 AM – 09:00 AM - US Pacific
* EST: 09:00 AM – 12:00 PM - US Eastern
* BRT: 11:00 AM – 02:00 PM - Brazil
* GMT: 02:00 PM – 05:00 PM - England, Lisbon
* CET: 03:00 PM – 06:00 PM - Germany, Brno (Czech Republic)

Reference
---------

### Communication
* Active community members/organizations:
    * Alma?
    * Microsoft
    * G-Research (Pulp Manager)
    * Katello
    * ATIX
    * Trustify?
    * Other "internal" users outside of the team
* Relevant meetings:
    * Pulp/Katello Integration meeting
    * Pulp/Katello/Community meeting
    * Larger Red Hat project-mgt meetings
    * Any other commmunication mtgs
 
### Supporting documents

* Conference artifacts
    * Last year planning hackmd: [2025 initial pulpcon planning]
    * Call for Proposal (discourse):
        * When we have date, open the "Call for Proposal"
        * [2025 cfp]
    * Schedule announce (internal):
        * Curate and build the schedule (for organizers only)
        * [2025 schedule planning]
    * Schedule announce (discourse):
        * When official schedule is ready, announce it (discourse)
        * [2024 schedule announce]
    * Public schedule (hackmd):
        * The official document with the schedule
        * [2025 hackmd schedule]
    * Welcome slides (hackmd slides):
        * Slides used as PulpCon "background" screen
        * [2025 welcome slides]
    * Event Survery (internal):
        * The after-event survery for the event
        * TODO: get a reference

### Week Candidates

* **Week 0 (Oct 26 - Nov 1)**
  * Oct 28 (Wed): 🇨🇿 Independent Czechoslovak State Day [National Public Holiday]
* **WEEK 1 (Nov 2 - Nov 8)**
  * Nov 02 (Mon): 🇧🇷 All Souls' Day (Dia dos Finados) [National Public Holiday]
  * Nov 03 (Tue): 🇺🇸 Election Day [Major Observance / Schedule Disruption]
* **WEEK 2 (Nov 9 - Nov 15)**
  * Nov 11 (Wed): 🇺🇸Veterans Day [Federal Public Holiday]
  * Nov 11 (Wed): 🇩🇪 Carnival Season Launch (11:11 AM) [Regional Observance]
* ~~**Week 3 (Nov 16 - Nov 22)**~~ (risk of two days in czech)
  * Nov 16 (Mon): 🇨🇿 High risk of "bridge day" (Předprodloužený víkend)
  * Nov 17 (Tue): 🇨🇿 Struggle for Freedom & Democracy Day [National Public Holiday]
  * Nov 18 (Wed): 🇩🇪 Day of Repentance & Prayer (Buß- und Bettag) [Regional Holiday]
  * Nov 20 (Fri): 🇧🇷 Black Awareness Day (Dia da Consciência Negra) [National Public Holiday]
* ~~**Week 4 (Nov 23 - Nov 29)**~~ (thanksgiving week)
  * Nov 23 (Mon): 🇩🇪 Christmas Markets (Weihnachtsmärkte) Begin [Cultural Event]
  * Nov 26 (Thu): 🇺🇸 Thanksgiving Day [National Public Holiday / Blockout]
  * Nov 27 (Fri): 🇺🇸 Day After Thanksgiving / Black Friday [Federal Holiday / Blockout]
* **Week 5 (Nov 30)**
  * No major national public holiday conflicts scheduled

### CfP draft
<!-- links -->

[2025 initial pulpcon planning]: https://hackmd.io/@ggainey/pulpcon_2025_brainstorm
[2024 welcome slides]: https://hackmd.io/xnEoLJO4TFKlKcq1A4pU3w/

[2024 hackmd schedule]: https://hackmd.io/@pulp/pulpcon_2024_schedule
[2025 hackmd schedule]: https://hackmd.io/@pulp/pulpcon_2025_schedule

[2024 schedule announce]: https://discourse.pulpproject.org/t/pulpcon24-schedule/1793/2 

[2025 cfp]: https://discourse.pulpproject.org/t/virtual-pulpcon-2025/2119 

[2025 schedule planning]: https://docs.google.com/spreadsheets/d/12la6Zhy_FLlkUftV7KM0yuZs0_S9Z7wpeSVSUF7jsM4/edit?gid=1099172312#gid=1099172312 

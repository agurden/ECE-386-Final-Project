# Campus-service sources added December 4, 2026

Added 19 official Duke pages (14,592 extracted words) as 194 new embedding chunks.
The active corpus now contains 8,599 source records and 17,473 chunks. This is an
ordinary-RAG data expansion: MiniLM and Gemma settings are unchanged. No new
rules engine, model training, UI or multi-turn feature was added.

Pages were selected for stable student-service guidance, eligibility and public
contact/booking routes. Main content is extracted; useful link targets are kept.
Original HTML and cleaned text are saved under `data/raw/campus-*.html` / `.txt`.
Dates, final/requested URLs and HTML/text SHA-256 hashes are recorded in
`docs/campus_resource_snapshot.json`. Existing source snapshots were not refreshed.

## Added pages

| Source | Scope |
|---|---|
| [Duke Career Center: Career Advising and Handshake Appointments](https://careerhub.students.duke.edu/resources/career-advising/) | Career services and appointment instructions. Preserve student/alumni and first-year restrictions. No live appointment availability. |
| [Duke Dining: Food Security Resources and Feed Every Devil](https://students.duke.edu/living/dining/food-security-resources-2/) | Food support referrals; preserve undergraduate versus graduate/professional pantry eligibility. The page carries an older update date; current eligibility and availability require confirmation. |
| [DukeLIFE: Financial Support and Food-Point Help](https://dukelife.duke.edu/financial-support/) | Office referrals for food insecurity, emergency housing and financial counseling; no individual aid determination or financial advice. |
| [DukeReach: Student Emergency Funding](https://students.duke.edu/wellness/dukereach/student-emergency-funding/) | Public application process and stated exclusions, not guaranteed approval or personal aid eligibility. Do not infer medical, tax or legal advice from this funding page. |
| [Duke OIT: Service Desk, Help Tickets and Technology Support](https://oit.duke.edu/help/) | Support channels and ticket links. Hours, outage notices and same-day opening announcements are snapshot information, not live status. |
| [Duke OIT: Student Technology, Software, Printing and Labs](https://oit.duke.edu/resources/students/) | Student IT services, software, printing and account setup. Do not infer live availability, current prices or access to private accounts. |
| [Duke OIT: eduroam Wi-Fi at Other Universities](https://oit.duke.edu/service/eduroam/) | How eduroam works and advance configuration. No credentials collected and no live network-status claims. |
| [Duke OIT Service Desk: Device Checkout and Loaner Equipment](https://equipment.servicedesk.oit.duke.edu/index.html) | Public borrowing process and eligibility; quantities, prices, checkout periods and availability can change. No live stock or reservations. |
| [Duke Student Affairs: Student Organizations and DukeGroups](https://students.duke.edu/belonging/get-involved/student-organizations/) | Finding and participating in student organizations; recognition categories and eligibility must retain their labels. Not a live club/event directory. |
| [Duke Student Affairs: Student Involvement and Leadership](https://students.duke.edu/belonging/get-involved/student-involvement-and-leadership/) | Student involvement support and office roles; personnel and events are snapshot-specific. |
| [Duke Housing: Amenities, Services and Maintenance Requests](https://students.duke.edu/living/housing/amenities-services/) | Residence-life services, maintenance and emergency-versus-routine contact routes. Do not promise work-order response time or personal housing eligibility. |
| [Duke Housing: Contact Housing and Residence Life](https://students.duke.edu/living/housing/contact-us/) | Housing support contacts and routine versus urgent maintenance; office hours and staff may change. |
| [Duke Parking and Transportation: Buses, Vans and Transit Tracking](https://parking.duke.edu/buses-vans/) | Transit services and where to find tracking. Route times, closures, fares and GoPass rules are dated snapshots; cannot answer live bus arrivals. |
| [Duke Parking and Transportation: Bicycling on Campus](https://parking.duke.edu/alternative-transportation/bicycling/) | Bicycle registration, parking and support information. Availability and operating arrangements may change. |
| [Duke Libraries: Borrowing and Library-Account Eligibility](https://library.duke.edu/using/borrowing) | Borrowing policies by affiliation; preserve undergraduate versus other borrower categories and snapshot loan periods. |
| [Duke Libraries: Find Library Spaces and Reserve Group Study Rooms](https://library.duke.edu/using/library-spaces) | Space finder and reservation process, not live room availability. Space counts, features and reservable status are snapshots. |
| [Duke Libraries: Ask a Librarian and Research Consultations](https://library.duke.edu/research/ask) | Research assistance channels and consultation scheduling. Ignore captured chat-availability banners for current-status questions; hours are snapshot-only. |
| [Duke Registrar: Reserve a Classroom with 25Live](https://registrar.duke.edu/student-resources/reserve-classroom/) | How to request reservable university space; permissions depend on school/unit and no room availability is captured. |
| [Duke International Student Center: Ways to Connect](https://students.duke.edu/belonging/icr/disc/ways-to-connect/) | International student community and support channels, not individual immigration or visa advice; program dates may change. |

## Limits and curation

- These are snapshots, not live bus positions, room openings, event schedules,
  inventory, service outages or appointment slots. Dated announcements in public
  pages must not be applied as current facts after the snapshot date.
- Preserve audience distinctions: the food-support directory's graduate pantry
  is not automatically an undergraduate service; career advising includes
  first-year/alumni restrictions; equipment rental differs by affiliation.
- Food-security material includes a visibly older update date. It is retained as
  an official referral directory, not a guarantee of current eligibility. Verify
  details at the linked service before relying on them.
- Linked external booking systems are preserved as destinations, not crawled.
  No sign-ins, accounts, form submissions or private student data were accessed.
- Library-space JavaScript placeholders were removed; only static instructions
  and links are indexed. One ARC study-room candidate failed substantive-content
  validation and is disabled with its reason in the seed manifest.
- CareerHub's article-specific selector excludes its large unrelated resource
  navigation; a whole-page/body fallback is not used.

## Refresh

```powershell
.\.venv\Scripts\python.exe src/collect_resources.py --seeds data/campus_resource_seeds.json --report docs/campus_resource_snapshot.json --keep-links
.\.venv\Scripts\python.exe src/ingest.py
.\.venv\Scripts\python.exe src/retrieve.py build
.\.venv\Scripts\python.exe src/check_campus_resources.py --generate
```

Index construction reuses unchanged vectors. During this update, a temporary
incremental refresh used the same existing chunk/token-fitting functions for
only the 19 additions after template cleanup; all 17,279 original chunks were
retained. The ordinary full-ingestion commands above reproduce the collection.
Long-URL token windows are fitted to the embedding budget rather than truncated.

The eight development retrieval questions are in `src/check_campus_resources.py`.
Expected-source hit@3 is a routing smoke check, not semantic recall or answer
accuracy, and these questions were selected to match the new material. The five
reserved project-evaluation questions remain untouched. Results are in
`results/campus_resource_retrieval.json`; model smoke answers, including a
live-arrival abstention probe, are in `results/campus_resource_answers.json`.
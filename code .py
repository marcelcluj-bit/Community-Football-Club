import os, textwrap, zipfile, json, csv
from pathlib import Path
base=Path("/mnt/data/community-football-club")
(base/"docs").mkdir(parents=True, exist_ok=True)
(base/"diagrams").mkdir(exist_ok=True)
(base/"budget").mkdir(exist_ok=True)
(base/"src").mkdir(exist_ok=True)






root=Path("/mnt/data/community-football-club")
files={}
files["README.md"] = """# Club de fotbal comunitar | Community Football Club

**Proiect bilingv (RO/EN) – model de proiect local, pregătit pentru GitHub.**  
**Versiune:** 0.1 | **Data:** 27 noiembrie 2026 | **Status:** concept – necesită adaptare locală și validare juridică/financiară.

> **Ipoteze de lucru / Working assumptions:** comunitate din România; club de fotbal de bază, nonprofit; 60–90 copii și adolescenți în primul an; 2 grupe de vârstă; utilizare/închiriere teren existent; orizont inițial 12 luni. Localitatea, populația, terenul, numărul de beneficiari și costurile trebuie validate înainte de depunere.

## Scop / Purpose
Înființarea și operarea unui club comunitar sigur, accesibil și transparent, care oferă antrenamente regulate, participare competițională și activități educative pentru copii și tineri, cu atenție la incluziune, sănătate, voluntariat și implicarea comunității.

Establish and operate a safe, accessible and transparent grassroots football club offering regular training, competition participation and educational activities for children and young people, with a focus on inclusion, health, volunteering and community participation.

## Structura depozitului / Repository structure
- `docs/PROJECT_RO.md` – proiect complet în română
- `docs/PROJECT_EN.md` – full project in English
- `docs/TOKENIZATION.md` – opțiuni și garduri de siguranță pentru tokenizare
- `diagrams/` – diagrame Mermaid: stakeholder, problem/objective trees, risk tree, SWOT, Ishikawa, Gantt
- `budget/budget.csv` – buget orientativ pe 12 luni (RON)
- `budget/personnel.csv` – personal și costuri orientative
- `src/budget_summary.py` – script Python pentru totaluri și categorii
- `LICENSE` – MIT pentru materialele proiectului (nu conferă drepturi asupra mărcilor/identității clubului)

## Cum se folosește / How to use
1. Înlocuiți `[LOCALITATE]`, `[JUDEȚ]`, `[NUME CLUB]` și toate ipotezele.
2. Cereți oferte locale pentru teren, echipamente, transport, servicii medicale și asigurări.
3. Obțineți consultanță de la un contabil, jurist și specialist în finanțarea sportului.
4. Adaptați bugetul la ghidul finanțatorului și la regulile autorității locale.
5. Nu lansați o ofertă de tokenuri înainte de analiza juridică și fiscală.

## Important
Acesta este un model de planificare, nu o cerere de finanțare completă, opinie juridică, recomandare de investiții sau ofertă de valori mobiliare/criptoactive. Nu presupune aprobarea finanțării publice. Sumele sunt estimări de lucru, nu cotații.

## License
MIT – see `LICENSE`.
"""
files["docs/PROJECT_RO.md"] = """# PROIECT: CLUB DE FOTBAL COMUNITAR – [NUME CLUB]

## 1. Fișa proiectului
**Solicitant propus:** Asociația/clubul sportiv nonprofit [NUME], de înființat sau desemnat.  
**Localizare:** [LOCALITATE], [JUDEȚ], România.  
**Durată:** 12 luni pentru lansare; model operațional multianual.  
**Beneficiari direcți:** 60–90 copii și adolescenți, fete și băieți, în două grupe inițiale.  
**Beneficiari indirecți:** familii, școli, voluntari și comunitatea locală.  
**Scop:** creșterea participării regulate la sport și dezvoltarea unui cadru comunitar sigur, incluziv și sustenabil prin fotbal.

### Obiective SMART
1. Până la luna 3, înființarea/organizarea structurii, aprobarea regulamentelor, politicilor de protecție a minorilor și contractarea terenului.
2. Până la luna 4, recrutarea a minimum 60 de participanți, cu țintă de minimum 30% fete (țintă adaptabilă după consultare).
3. Din luna 4, organizarea a minimum 3 sesiuni de antrenament pe săptămână pentru fiecare grupă.
4. Până la luna 12, menținerea a minimum 75% dintre participanții înscriși și organizarea a două evenimente comunitare.
5. Publicarea trimestrială a unui raport financiar și de impact, cu date agregate și protejarea datelor personale.

## 2. Analiza stakeholderilor (părților interesate)
| Stakeholder | Interes / așteptări | Influență | Contribuție | Strategie |
|---|---|---:|---|---|
| Copii și tineri | acces sigur, antrenamente, respect | medie | participare, feedback | consultare periodică, vocea copiilor |
| Părinți/tutori | siguranță, costuri accesibile, progres | mare | acorduri, sprijin | întâlniri, canal de sesizări |
| Primărie/Consiliu local | impact public, legalitate, buget | mare | posibil teren/finanțare | propunere documentată, raportare |
| Școli/grădinițe | activități complementare | medie | informare, spații | parteneriate scrise |
| Direcția județeană pentru sport / AJF | conformitate și competiții | mare | îndrumare/afiliere | consultare înainte de lansare |
| Sponsori și firme locale | vizibilitate, impact | medie-mare | bani/echipamente | pachete transparente |
| Antrenori și personal medical | condiții profesionale | mare | servicii specializate | contracte, verificări, formare |
| ONG-uri/servicii sociale | incluziune și protecție | medie | referire beneficiari | protocoale |
| Comunitate/diaspora | apartenență, transparență | medie | donații/voluntariat | raport public, evenimente |
| Furnizori/administrator teren | plăți, program, siguranță | medie | infrastructură | contract și SLA |

## 3. Arborele problemelor
**Efecte:** sedentarism și oportunități reduse de sport; izolare socială; acces inegal la activități; talent local neidentificat; presiune pe familii.  
**Problema centrală:** copiii și tinerii din [LOCALITATE] nu au acces constant, accesibil și organizat la fotbal comunitar de calitate.  
**Cauze directe:** lipsa unei structuri coordonatoare; acces limitat la teren și echipamente; costuri suportate de familii; deficit de antrenori calificați; transport dificil; lipsa politicilor de protecție și a finanțării predictibile.  
**Cauze sistemice:** colaborare insuficientă între autorități, școli și comunitate; planificare multianuală redusă; date locale insuficiente privind cererea și barierele de acces.

## 4. Arborele obiectivelor
**Impact:** comunitate mai sănătoasă, conectată și activă.  
**Obiectiv general:** acces sustenabil și echitabil la fotbal organizat pentru copii și tineri.  
**Rezultate:** (R1) club funcțional și guvernanță transparentă; (R2) antrenamente regulate și sigure; (R3) participare incluzivă; (R4) parteneriate și finanțare diversificată; (R5) monitorizare și îmbunătățire.  
**Mijloace:** constituire legală; teren și echipamente; personal calificat; burse/scutiri; transport; politici de safeguarding; sponsorizări și finanțări publice/nerambursabile; raportare.

## 5. SWOT
| Puncte tari | Puncte slabe |
|---|---|
| identitate comunitară; costuri inițiale controlabile dacă există teren; voluntariat; impact vizibil | dependență inițială de granturi; capacitate administrativă mică; lipsă de istoric; disponibilitate limitată a terenului |
| Oportunități | Amenințări |
| parteneriate cu școli/primărie; sponsori locali și diaspora; granturi; fotbal feminin; evenimente | creșterea costurilor; accidentări; fluctuația voluntarilor; acces redus la teren; schimbări de reguli/finanțare; incidente de protecție a minorilor |

## 6. Analiza riscurilor și arborele riscurilor
**Arbore:**  
- Risc strategic: finanțare insuficientă → activitate întreruptă.  
- Risc operațional: indisponibilitate teren/personal → antrenamente anulate.  
- Risc de siguranță: accidentare, abuz, bullying → prejudicii și pierderea încrederii.  
- Risc de conformitate: lipsă avize/afiliere/contracte → sancțiuni sau imposibilitatea participării.  
- Risc reputațional/digital: gestionare slabă a datelor/imaginilor minorilor → plângeri și pierderea încrederii.  
- Risc financiar: depășiri de buget/fraudă → deficit.

| Risc | Prob. (1–5) | Impact (1–5) | Măsură | Responsabil |
|---|---:|---:|---|---|
| finanțare sub necesar | 4 | 5 | finanțare mixtă, rezervă 5%, praguri de cheltuire | manager/trezorier |
| lipsă teren | 3 | 5 | contract multianual și teren alternativ | manager |
| accidentare | 3 | 4 | evaluare, prim ajutor, asigurare, protocol | antrenor |
| incident safeguarding | 2 | 5 | verificări personal, cod de conduită, responsabil desemnat, raportare | responsabil protecție |
| abandon participanți | 3 | 3 | consultare, burse, program flexibil | coordonator |
| creștere prețuri | 4 | 3 | oferte multiple, rezervă, revizuire trimestrială | trezorier |
| neconformitate tokenizare | 2 | 5 | fără ofertă până la aviz juridic/ASF și analiză MiCA/alte regimuri | board/jurist |

## 7. Diagrama Ishikawa (cauze ale problemei centrale)
- **Oameni:** puțini antrenori, voluntari insuficienți, competențe administrative limitate.
- **Metode:** lipsa unui curriculum, reguli neclare, monitorizare neregulată.
- **Mijloace/echipamente:** mingi, porți, veste, trusă medicală insuficiente.
- **Infrastructură:** teren indisponibil, vestiare/iluminat/transport limitate.
- **Finanțe:** lipsa bugetului predictibil, costuri pentru familii, dependență de un sponsor.
- **Mediu/comunitate:** colaborare slabă, distanțe, percepții restrictive privind participarea fetelor.
- **Măsurare/guvernanță:** lipsa indicatorilor, raportării și procedurilor de protecție.

## 8. Lista activităților și livrabile
| ID | Activitate | Perioadă | Livrabil |
|---|---|---|---|
| A1 | consultare comunitară și sondaj | L1 | raport de nevoi |
| A2 | alegerea formei juridice și înființare | L1–L2 | acte și statut |
| A3 | consultare AJF/DJST și pași de recunoaștere | L1–L3 | listă conformitate |
| A4 | contract teren și asigurări | L2–L3 | contracte |
| A5 | politici: protecția minorilor, GDPR, sănătate și siguranță | L2–L3 | politici aprobate |
| A6 | recrutare și verificare personal | L2–L3 | contracte/fișe |
| A7 | achiziție echipamente | L3 | inventar |
| A8 | înscriere și selecție incluzivă | L3–L4 | registru securizat |
| A9 | antrenamente și educație sportivă | L4–L12 | prezențe și planuri |
| A10 | competiții/amicale și transport | L5–L12 | calendar și rezultate |
| A11 | evenimente comunitare | L6, L10 | două evenimente |
| A12 | monitorizare, evaluare și raportare | trimestrial | rapoarte |
| A13 | plan de finanțare anul 2 | L10–L12 | buget și acorduri |

## 9. Calendar Gantt (12 luni)
| Activitate | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Consultare/nevoi | ■ | | | | | | | | | | | |
| Înființare/conformitate | ■ | ■ | ■ | | | | | | | | | |
| Teren și asigurări | | ■ | ■ | | | | | | | | | |
| Politici safeguarding/GDPR | | ■ | ■ | | | | | | | | | |
| Recrutare personal | | ■ | ■ | | | | | | | | | |
| Echipamente | | | ■ | | | | | | | | | |
| Înscriere | | | ■ | ■ | | | | | | | | |
| Antrenamente | | | | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ |
| Competiții/amicale | | | | | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ |
| Evenimente comunitare | | | | | | ■ | | | | ■ | | |
| Monitorizare/raportare | | | | ■ | | ■ | | | ■ | | | ■ |
| Plan anul 2 | | | | | | | | | | ■ | ■ | ■ |

## 10. Buget orientativ – anul 1
**Total estimativ: 450.000 RON**, inclusiv rezervă. Vezi `../budget/budget.csv` pentru linii și formule de verificat. Valoarea este un scenariu de planificare, nu deviz sau ofertă. Nu include achiziția/construcția unui stadion sau salarii de jucători profesioniști.

| Categoria | Estimare RON |
|---|---:|
| personal și servicii specializate | 246.000 |
| teren, utilități și mentenanță | 48.000 |
| echipamente și materiale | 42.000 |
| competiții, arbitraj și transport | 35.000 |
| sănătate, siguranță și asigurări | 12.000 |
| incluziune/burse/transport social | 20.000 |
| administrare, contabilitate, IT și comunicare | 25.000 |
| rezervă de risc | 22.000 |
| **TOTAL** | **450.000** |

### Surse de finanțare – țintă, nu angajamente
- buget local / finanțare nerambursabilă în condițiile legii și ale apelului: 35% (157.500 RON);
- sponsorizări locale: 25% (112.500 RON);
- granturi naționale/europene: 20% (90.000 RON);
- contribuții/donații ale comunității și diasporei: 10% (45.000 RON);
- cotizații accesibile și evenimente: 5% (22.500 RON);
- contribuții în natură evaluate transparent: 5% (22.500 RON).

Nicio sursă nu este garantată. Evitați dubla finanțare a aceleiași cheltuieli. Finanțarea publică se solicită numai prin procedura și eligibilitatea aplicabile.

## 11. Personal de implementare și personal recurent
| Rol | Implementare | Operare ulterioară | Observații |
|---|---:|---:|---|
| Manager proiect/club | 0,75 normă, 12 luni | 0,5–0,75 normă | coordonare, finanțare, raportare |
| Antrenor principal | 1 normă, 12 luni | 1 normă | calificare cerută de regulamente |
| Antrenor secundar | 0,5 normă, 10 luni | 0,5 normă | grupe și înlocuire |
| Coordonator administrativ | 0,5 normă, 12 luni | 0,5 normă | înscrieri, program, achiziții |
| Medic/fizioterapeut | contract servicii | contract servicii | evaluări, prim ajutor, recuperare |
| Contabil | contract servicii | contract servicii | evidență și raportare |
| Responsabil safeguarding/GDPR | rol desemnat/servicii | rol desemnat | poate fi cumul limitat doar dacă există competență și independență |
| Îngrijitor/administrator teren | servicii/partener | 0,5 normă sau contract | depinde de teren |
| Voluntari | 6–10 | 6–10 | nu substituie roluri profesionale obligatorii |

**Atenție la bugetul local:** personalul clubului nu devine automat personal al primăriei și nu trebuie introdus automat în organigrama locală. Dacă autoritatea locală creează/finanțează un serviciu sau o structură publică, posturile, salarizarea și organigrama se aprobă separat, conform legislației și deciziilor autorității. Pentru un club privat nonprofit, personalul se bugetează în bugetul clubului și se plătește de entitatea angajatoare, inclusiv din finanțări publice numai dacă regulile programului permit.

## 12. Monitorizare și evaluare
| Indicator | Țintă anul 1 | Sursă |
|---|---:|---|
| copii/tineri înscriși | 60–90 | registru cu acces restricționat |
| prezență medie la antrenamente | ≥75% | foi de prezență |
| retenție anuală | ≥75% | comparație înscrieri |
| participante fete | țintă ≥30% | date agregate, voluntare unde e cazul |
| sesiuni realizate | ≥3/săptămână/grupă | jurnal antrenament |
| evenimente comunitare | ≥2 | rapoarte |
| raport financiar public | 4/an | rapoarte agregate |
| incidente de siguranță raportate și gestionate | 100% conform procedurii | registru confidențial |

## 13. Guvernanță, protecția minorilor și date
- cod de conduită pentru angajați, voluntari, părinți și sportivi;
- verificarea eligibilității și antecedentelor personalului în limitele legii;
- responsabil desemnat pentru protecția copilului și canal confidențial de sesizare;
- reguli pentru fotografii, filmări, consimțământ și publicare;
- colectarea minimului de date personale, control de acces și perioade de păstrare;
- proceduri de prim ajutor, incidente, transport și predare/preluare minori;
- acces nediscriminatoriu, burse și adaptări rezonabile.

## 14. Sustenabilitate
Venituri diversificate, parteneriate cu școli și autorități, formare antrenori, burse pentru familii cu venituri reduse, transparență trimestrială și plan operațional anual. Nu se bazează cheltuielile permanente exclusiv pe o finanțare punctuală sau pe tokenizare.

## 15. Condiții înainte de lansare
Validarea nevoii prin consultare; stabilirea localității și terenului; oferte de preț; forma juridică; statut și guvernanță; consultare AJF/DJST; eligibilitatea finanțării publice; protecția minorilor; GDPR; asigurări; contabilitate; avize și contracte aplicabile.
"""
files["docs/PROJECT_EN.md"] = """# PROJECT: COMMUNITY FOOTBALL CLUB – [CLUB NAME]

## 1. Project brief
**Proposed applicant:** [NAME] nonprofit sports association/club, to be established or designated.  
**Location:** [LOCALITY], [COUNTY], Romania.  
**Duration:** 12-month launch phase; multi-year operating model.  
**Direct beneficiaries:** 60–90 children and teenagers, girls and boys, in two initial age groups.  
**Indirect beneficiaries:** families, schools, volunteers and the local community.  
**Purpose:** increase regular participation in sport and develop a safe, inclusive and sustainable community football environment.

### SMART objectives
1. By month 3, establish the governance structure, approve operating rules and child safeguarding policies, and secure a pitch agreement.
2. By month 4, enrol at least 60 participants, with a planning target of at least 30% girls (to be adapted after consultation).
3. From month 4, deliver at least 3 training sessions per week for each group.
4. By month 12, retain at least 75% of enrolled participants and deliver two community events.
5. Publish quarterly financial and impact reports using aggregated data and protecting personal information.

## 2. Stakeholder analysis
| Stakeholder | Interest/expectations | Influence | Contribution | Engagement |
|---|---|---:|---|---|
| Children and young people | safe access, training, respect | medium | participation, feedback | regular consultation, child voice |
| Parents/guardians | safety, affordability, progress | high | consent, support | meetings, complaints channel |
| Mayor/local council | public value, compliance, budget | high | possible facilities/funding | documented proposal, reporting |
| Schools | complementary activities | medium | referrals, venues | written partnerships |
| County sports authority / County FA | compliance and competitions | high | guidance/affiliation | pre-launch consultation |
| Sponsors/local businesses | visibility, impact | medium-high | cash/equipment | transparent sponsorship packages |
| Coaches/medical staff | professional conditions | high | specialist services | contracts, checks, training |
| NGOs/social services | inclusion and safeguarding | medium | referrals | protocols |
| Community/diaspora | belonging, transparency | medium | donations/volunteering | public reports, events |
| Suppliers/pitch operator | payment, schedule, safety | medium | infrastructure | contract and service levels |

## 3. Problem tree
**Effects:** inactivity and fewer sporting opportunities; social isolation; unequal access; local talent overlooked; pressure on families.  
**Core problem:** children and young people in [LOCALITY] lack consistent, affordable and organised access to quality grassroots football.  
**Direct causes:** no coordinating structure; limited pitch/equipment access; family-borne costs; shortage of qualified coaches; transport barriers; missing safeguarding policies and predictable funding.  
**Systemic causes:** weak cooperation among local authorities, schools and community; limited multi-year planning; insufficient local demand/barrier data.

## 4. Objective tree
**Impact:** a healthier, more connected and active community.  
**Overall objective:** sustainable and equitable access to organised football for children and young people.  
**Outcomes:** (O1) functional club and transparent governance; (O2) regular safe training; (O3) inclusive participation; (O4) partnerships and diversified funding; (O5) monitoring and continuous improvement.  
**Means:** legal establishment; pitch and equipment; qualified staff; scholarships/fee waivers; transport; safeguarding policies; sponsorship and eligible public/grant funding; reporting.

## 5. SWOT
| Strengths | Weaknesses |
|---|---|
| community identity; manageable start-up if a pitch is available; volunteering; visible impact | initial grant dependence; limited administrative capacity; no track record; uncertain pitch availability |
| Opportunities | Threats |
| school/municipal partnerships; local and diaspora sponsors; grants; girls' football; events | rising costs; injuries; volunteer turnover; pitch access; funding/rule changes; child safeguarding incidents |

## 6. Risk analysis and risk tree
**Risk tree:**  
- Strategic: insufficient funding → interrupted activities.  
- Operational: pitch/staff unavailable → cancelled training.  
- Safeguarding: injury, abuse, bullying → harm and loss of trust.  
- Compliance: missing approvals/affiliation/contracts → sanctions or inability to compete.  
- Reputational/digital: mishandled child images/data → complaints and loss of trust.  
- Financial: overspending/fraud → deficit.

| Risk | Likelihood (1–5) | Impact (1–5) | Mitigation | Owner |
|---|---:|---:|---|---|
| funding shortfall | 4 | 5 | mixed funding, 5% contingency, spending gates | manager/treasurer |
| pitch unavailable | 3 | 5 | multi-year agreement and backup venue | manager |
| injury | 3 | 4 | screening, first aid, insurance, protocol | coach |
| safeguarding incident | 2 | 5 | staff checks, code of conduct, designated lead, reporting | safeguarding lead |
| participant dropout | 3 | 3 | consultation, scholarships, flexible schedule | coordinator |
| price inflation | 4 | 3 | multiple quotes, contingency, quarterly review | treasurer |
| tokenisation non-compliance | 2 | 5 | no offer before legal/financial and regulatory review | board/counsel |

## 7. Ishikawa (fishbone) – causes of the core problem
- **People:** too few coaches, insufficient volunteers, limited administrative skills.
- **Methods:** no curriculum, unclear rules, irregular monitoring.
- **Equipment:** insufficient balls, goals, bibs and first-aid supplies.
- **Infrastructure:** unavailable pitch, limited changing rooms/lighting/transport.
- **Finance:** unpredictable budget, family costs, reliance on one sponsor.
- **Community/environment:** weak collaboration, distance, restrictive attitudes to girls' participation.
- **Measurement/governance:** missing indicators, reporting and safeguarding procedures.

## 8. Activity list and deliverables
| ID | Activity | Timing | Deliverable |
|---|---|---|---|
| A1 | community consultation and survey | M1 | needs report |
| A2 | select legal form and establish entity | M1–M2 | registration documents |
| A3 | consult County FA/sports authority on recognition | M1–M3 | compliance checklist |
| A4 | pitch agreement and insurance | M2–M3 | contracts |
| A5 | safeguarding, GDPR, health and safety policies | M2–M3 | approved policies |
| A6 | recruit and vet staff | M2–M3 | contracts/check records |
| A7 | procure equipment | M3 | inventory |
| A8 | inclusive enrolment | M3–M4 | secure participant register |
| A9 | training and sports education | M4–M12 | attendance and session plans |
| A10 | competitions/friendlies and transport | M5–M12 | calendar and results |
| A11 | community events | M6, M10 | two events |
| A12 | monitoring, evaluation and reporting | quarterly | reports |
| A13 | year-two funding plan | M10–M12 | budget and agreements |

## 9. 12-month Gantt
| Activity | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Needs consultation | ■ | | | | | | | | | | | |
| Establishment/compliance | ■ | ■ | ■ | | | | | | | | | |
| Pitch and insurance | | ■ | ■ | | | | | | | | | |
| Safeguarding/GDPR policies | | ■ | ■ | | | | | | | | | |
| Staff recruitment | | ■ | ■ | | | | | | | | | |
| Equipment | | | ■ | | | | | | | | | |
| Enrolment | | | ■ | ■ | | | | | | | | |
| Training | | | | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ |
| Competitions/friendlies | | | | | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ |
| Community events | | | | | | ■ | | | | ■ | | |
| Monitoring/reporting | | | | ■ | | ■ | | | ■ | | | ■ |
| Year-two plan | | | | | | | | | | ■ | ■ | ■ |

## 10. Indicative year-one budget
**Estimated total: RON 450,000**, including contingency. See `../budget/budget.csv`. This is a planning scenario, not a quotation or approved cost plan. It excludes stadium construction/purchase and professional player salaries.

| Category | Estimate RON |
|---|---:|
| staff and specialist services | 246,000 |
| pitch, utilities and maintenance | 48,000 |
| equipment and materials | 42,000 |
| competitions, referees and transport | 35,000 |
| health, safety and insurance | 12,000 |
| inclusion/scholarships/social transport | 20,000 |
| administration, accounting, IT and communication | 25,000 |
| contingency | 22,000 |
| **TOTAL** | **450,000** |

### Target funding mix – not commitments
- local budget / eligible grant under applicable rules: 35% (RON 157,500);
- local sponsorship: 25% (RON 112,500);
- national/EU grants: 20% (RON 90,000);
- community and diaspora donations: 10% (RON 45,000);
- affordable fees and events: 5% (RON 22,500);
- transparently valued in-kind support: 5% (RON 22,500).

No source is guaranteed. Avoid double-funding the same cost. Public funding is subject to the applicable procedure and eligibility rules.

## 11. Implementation team and ongoing staff
| Role | Implementation | Ongoing operation | Notes |
|---|---:|---:|---|
| Club/project manager | 0.75 FTE, 12 months | 0.5–0.75 FTE | coordination, funding, reporting |
| Head coach | 1 FTE, 12 months | 1 FTE | qualification required by rules |
| Assistant coach | 0.5 FTE, 10 months | 0.5 FTE | groups and cover |
| Administration coordinator | 0.5 FTE, 12 months | 0.5 FTE | enrolment, schedule, procurement |
| Doctor/physiotherapist | service contract | service contract | screening, first aid, recovery |
| Accountant | service contract | service contract | accounts and reporting |
| Safeguarding/GDPR lead | designated role/services | designated role | competence and independence required |
| Groundskeeper/pitch manager | service/partner | 0.5 FTE or contract | depends on venue |
| Volunteers | 6–10 | 6–10 | do not replace mandatory professional roles |

**Local-government staffing caution:** club employees do not automatically become municipal employees and must not automatically be added to the municipality's staffing chart. If the local authority creates/funds a public service or public structure, posts, pay and staffing must be approved separately under applicable law and authority decisions. For a private nonprofit club, staff belong in the club's own budget and are employed/paid by the club; public grant funding may cover them only where the funding rules allow.

## 12. Monitoring and evaluation
| Indicator | Year-one target | Evidence |
|---|---:|---|
| enrolled children/young people | 60–90 | access-controlled register |
| average training attendance | ≥75% | attendance sheets |
| annual retention | ≥75% | enrolment comparison |
| girls participating | target ≥30% | aggregated data, voluntary where applicable |
| sessions delivered | ≥3/week/group | training log |
| community events | ≥2 | event reports |
| public financial report | 4/year | aggregated reports |
| safety incidents reported and handled | 100% per procedure | confidential log |

## 13. Governance, child safeguarding and data
- code of conduct for employees, volunteers, parents and players;
- eligibility/background checks for staff within the law;
- designated child safeguarding lead and confidential reporting channel;
- rules for photography, video, consent and publication;
- data minimisation, access controls and retention periods;
- first aid, incident, transport and child handover procedures;
- non-discriminatory access, scholarships and reasonable adjustments.

## 14. Sustainability
Diversified income, school/municipal partnerships, coach development, scholarships for low-income families, quarterly transparency and annual operating plans. Permanent costs must not rely solely on one-off grants or tokenisation.

## 15. Pre-launch gates
Validate demand; select locality and venue; obtain quotations; settle legal form; approve governance; consult County FA/sports authority; confirm public-funding eligibility; implement safeguarding/GDPR; arrange insurance, accounting, permits and contracts.
"""
files["docs/TOKENIZATION.md"] = """# Tokenizare comunitară / Community tokenisation – concept note

## RO – Principiu
Tokenizarea poate fi explorată doar ca mecanism opțional de finanțare comunitară, separat de finanțarea publică și de bugetul operațional de bază. Scopul social nu justifică ocolirea reglementărilor financiare.

### Modelul preferat pentru faza de explorare
1. **Donație/sprijin fără randament:** contribuții în bani sau active digitale, fără promisiune de profit, dobândă, dividende, rambursare sau apreciere. Chiar și așa, trebuie verificate fiscalitatea, AML/CFT, sancțiunile, protecția consumatorului, custodia și regulile platformei.
2. **Token de acces/recunoaștere (non-transferabil sau cu transfer restricționat):** beneficii simbolice, de exemplu insignă digitală, acces la newsletter sau vot consultativ neobligatoriu. Nu oferă drepturi de proprietate, venit, profit, control asupra clubului sau valoare garantată. Evitați comercializarea ca investiție.
3. **Token cu drepturi economice / fracționare / profit-sharing / rambursare:** NU se lansează fără opinie juridică specializată și analiză de încadrare. Poate intra sub MiCA sau legislația instrumentelor financiare (MiFID II/Prospectus etc.), în funcție de drepturile atașate și structură. O etichetă de „utility token” nu determină singură clasificarea legală.

### Principii obligatorii
- Nu promiteți randament, lichiditate, listare pe exchange sau creșterea valorii.
- Nu vindeți tokenuri minorilor; nu colectați date excesive.
- Publicați utilizarea fondurilor, comisioanele, riscurile și raportările.
- Separare contabilă a fondurilor și control în două semnături.
- Verificați țara fiecărui cumpărător, sancțiuni, AML/KYC și restricții de marketing.
- Nu utilizați bugetul local pentru a garanta, răscumpăra sau susține prețul tokenului.
- Orice campanie globală necesită analiză de jurisdicție și distribuție; disponibilitatea online nu înseamnă acces legal în toate țările.

### Checklist înainte de orice lansare
1. Aviz juridic scris în România și în jurisdicțiile-țintă.
2. Clasificare: donație, voucher/utility, crypto-asset MiCA sau instrument financiar.
3. Analiză dacă emitentul, platforma, custodele, schimbul sau distribuitorul trebuie autorizat/notificat.
4. Analiză white paper și notificări MiCA, dacă se aplică; verificare excepții și condiții.
5. AML/CFT, sancțiuni, KYC, protecția datelor și securitate cibernetică.
6. Fiscalitate, contabilitate, TVA și tratamentul donațiilor.
7. Termeni, reclamații, rambursări, conflicte de interese și audit.
8. Aprobarea consiliului de administrație și publicarea documentației.

**Notă legală:** MiCA (Regulamentul UE 2023/1114) nu acoperă automat toate tokenurile: activele care sunt instrumente financiare pot rămâne în afara MiCA și pot intra sub alte norme financiare. Clasificarea depinde de substanța drepturilor și structurii, nu de numele tokenului. Consultați sursele oficiale actualizate și un avocat specializat înainte de orice ofertă.

## EN – Principle
Tokenisation may be explored only as an optional community-funding mechanism, separate from public funding and the club's core operating budget. A social purpose does not exempt a project from financial regulation.

### Preferred exploratory models
1. **Donation/support with no return:** contributions in fiat or digital assets with no promise of profit, interest, dividends, repayment or appreciation. Tax, AML/CFT, sanctions, consumer protection, custody and platform rules still need review.
2. **Access/recognition token (non-transferable or transfer-restricted):** symbolic benefits such as a digital badge, newsletter access or non-binding consultative polls. No ownership, revenue, profit, club control or guaranteed value. Do not market it as an investment.
3. **Token with economic rights / fractionalisation / profit-sharing / repayment:** DO NOT launch without specialist legal advice and classification analysis. Depending on rights and structure, it may fall under MiCA or financial-instrument rules (MiFID II/Prospectus, etc.). Calling it a “utility token” does not decide its legal classification.

### Mandatory principles
- No promises of yield, liquidity, exchange listing or price appreciation.
- No sales to minors; minimise personal data.
- Disclose use of proceeds, fees, risks and reporting.
- Segregated accounting and dual-approval controls.
- Check each buyer's jurisdiction, sanctions, AML/KYC and marketing restrictions.
- Do not use local-government funds to guarantee, buy back or support a token price.
- A global online campaign requires jurisdiction and distribution analysis; online availability does not make an offer lawful everywhere.

### Pre-launch checklist
1. Written legal advice in Romania and target jurisdictions.
2. Classification: donation, voucher/utility, MiCA crypto-asset or financial instrument.
3. Determine whether issuer, platform, custodian, exchange or distributor needs authorisation/notification.
4. MiCA white-paper and notification analysis where applicable; verify exemptions and conditions.
5. AML/CFT, sanctions, KYC, privacy and cybersecurity.
6. Tax, accounting, VAT and donation treatment.
7. Terms, complaints, refunds, conflicts of interest and audit.
8. Board approval and publication of documentation.

**Legal note:** MiCA (EU Regulation 2023/1114) does not automatically cover every token. Crypto-assets that qualify as financial instruments may fall outside MiCA and remain subject to other financial rules. Classification depends on the substance of rights and structure, not the token label. Check current official sources and obtain specialist legal advice before any offer.
"""
files["budget/budget.csv"] = """category,item,quantity,unit,unit_cost_ron,total_ron,notes
Personnel,Project/club manager,9,month,6500,58500,0.75 FTE equivalent planning allowance
Personnel,Head coach,12,month,6500,78000,1 FTE planning allowance
Personnel,Assistant coach,10,month,3500,35000,0.5 FTE planning allowance
Personnel,Administration coordinator,12,month,2500,30000,0.5 FTE planning allowance
Personnel,Medical/physio services,12,month,1500,18000,service contract estimate
Personnel,Accounting services,12,month,900,10800,service contract estimate
Personnel,Safeguarding/GDPR training and support,1,package,5700,5700,external support estimate
Facilities,Pitch rental and utilities,12,month,4000,48000,existing facility; no construction
Equipment,Training kits and balls,1,lot,18000,18000,initial purchase
Equipment,Goals/nets/cones/bibs/medical kit,1,lot,14000,14000,initial purchase
Equipment,Replacement and maintenance,1,lot,10000,10000,annual allowance
Competition,League registration/referees,1,lot,12000,12000,subject to competition rules
Competition,Transport,1,lot,15000,15000,route-dependent estimate
Competition,Match/event costs,1,lot,8000,8000,estimate
Health,Insurance and medical checks,1,lot,12000,12000,quotes required
Inclusion,Scholarships/fee waivers,1,lot,12000,12000,means-tested support
Inclusion,Social transport support,1,lot,8000,8000,means-tested support
Administration,Legal/accounting/registration support,1,lot,8000,8000,initial and annual
Administration,IT/communications/website,1,lot,7000,7000,estimate
Administration,Events and outreach,1,lot,10000,10000,estimate
Contingency,Contingency reserve,1,lot,22000,22000,approximate balancing reserve
"""
files["budget/personnel.csv"] = """role,phase,fraction_or_contract,duration_months,monthly_or_package_ron,annual_estimate_ron,ongoing_budget_owner
Project/club manager,implementation,0.75 FTE,12,6500,78000,club budget
Head coach,implementation and operation,1.0 FTE,12,6500,78000,club budget
Assistant coach,implementation and operation,0.5 FTE,10,3500,35000,club budget
Administration coordinator,implementation and operation,0.5 FTE,12,2500,30000,club budget
Medical/physio,service contract,as needed,12,1500,18000,club budget
Accountant,service contract,as needed,12,900,10800,club budget
Safeguarding/GDPR specialist,service/training,package,1,5700,5700,club budget
Groundskeeper,pitch operator/contract,depends on venue,12,0,0,venue contract or club budget
Volunteers,volunteer,6-10 people,12,0,0,volunteer expenses only where lawful
"""
files["src/budget_summary.py"] = '''"""Summarise the project's indicative CSV budget. Python 3.9+, standard library only."""
from csv import DictReader
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
BUDGET = ROOT / "budget" / "budget.csv"

def main():
    totals = defaultdict(int)
    grand_total = 0
    with BUDGET.open(encoding="utf-8-sig", newline="") as f:
        for row in DictReader(f):
            amount = int(row["total_ron"])
            totals[row["category"]] += amount
            grand_total += amount
    print("COMMUNITY FOOTBALL CLUB – INDICATIVE BUDGET")
    print("-" * 48)
    for category, amount in sorted(totals.items()):
        print(f"{category:20} {amount:>12,} RON")
    print("-" * 48)
    print(f"{'TOTAL':20} {grand_total:>12,} RON")

if __name__ == "__main__":
    main()
'''
files["diagrams/PROJECT_DIAGRAMS.md"] = """# Diagrame / Diagrams (Mermaid)

## Stakeholder influence-interest / Influență-interes
```mermaid
quadrantChart
    title Stakeholder map / Harta stakeholderilor
    x-axis Low interest --> High interest
    y-axis Low influence --> High influence
    quadrant-1 Manage closely
    quadrant-2 Keep satisfied
    quadrant-3 Monitor
    quadrant-4 Keep informed
    Local council: [0.65, 0.9]
    Parents: [0.9, 0.8]
    Children: [0.95, 0.55]
    Schools: [0.65, 0.55]
    County FA: [0.55, 0.85]
    Sponsors: [0.55, 0.65]
    Community: [0.8, 0.35]
```

## Problem tree / Arborele problemelor
```mermaid
flowchart TB
  E1[Less physical activity] --> P[No consistent, affordable organised grassroots football]
  E2[Social isolation] --> P
  E3[Unequal access] --> P
  C1[No coordinating structure] --> P
  C2[Limited pitch and equipment] --> P
  C3[Family costs and transport barriers] --> P
  C4[Shortage of qualified coaches] --> P
  C5[Unpredictable funding and weak partnerships] --> P
```

## Objective tree / Arborele obiectivelor
```mermaid
flowchart BT
  I[Healthier, connected and active community]
  O[Equitable and sustainable access to organised football]
  R1[Functional transparent club]
  R2[Regular safe training]
  R3[Inclusive participation]
  R4[Diversified funding and partnerships]
  M1[Legal setup and governance]
  M2[Pitch, equipment and qualified staff]
  M3[Scholarships and transport]
  M4[Reporting and monitoring]
  I --> O
  O --> R1
  O --> R2
  O --> R3
  O --> R4
  R1 --> M1
  R2 --> M2
  R3 --> M3
  R4 --> M4
```

## Risk tree / Arborele riscurilor
```mermaid
flowchart TB
  T[Project disruption / loss of trust]
  T --> F[Strategic: funding shortfall]
  T --> O[Operational: pitch or staff unavailable]
  T --> S[Safety: injury, abuse or bullying]
  T --> C[Compliance: missing approvals or contracts]
  T --> D[Digital/reputation: mishandled data or images]
  F --> F1[Mixed income, contingency, spending gates]
  O --> O1[Backup pitch and substitute staff]
  S --> S1[Safeguarding policy, training, reporting]
  C --> C1[Legal checklist and specialist advice]
  D --> D1[Data minimisation and access controls]
```

## Ishikawa / Fishbone
```mermaid
flowchart LR
  P[People: coach and volunteer gaps] --> X((Limited access to organised community football))
  M[Methods: no curriculum or procedures] --> X
  E[Equipment: insufficient kit] --> X
  I[Infrastructure: pitch and transport barriers] --> X
  F[Finance: unstable funding] --> X
  C[Community: weak partnerships] --> X
  G[Governance: weak measurement and safeguarding] --> X
```

## Gantt / Calendar
```mermaid
gantt
  title 12-month implementation plan / Plan de implementare
  dateFormat YYYY-MM-DD
  axisFormat %b
  section Setup
  Consultation and needs assessment :a1, 2027-01-01, 30d
  Legal setup and compliance :a2, after a1, 60d
  Pitch and insurance :a3, 2027-02-01, 60d
  Safeguarding and recruitment :a4, 2027-02-01, 60d
  Equipment and enrolment :a5, 2027-03-01, 45d
  section Delivery
  Training programme :b1, 2027-04-01, 275d
  Competitions and friendlies :b2, 2027-05-01, 245d
  Community events :b3, 2027-06-01, 30d
  Community event 2 :b4, 2027-10-01, 30d
  section Monitoring
  Quarterly reporting :c1, 2027-04-01, 275d
  Year-two sustainability plan :c2, 2027-10-01, 90d
```
"""
files["SOURCES.md"] = """# Sources and legal starting points / Surse și repere juridice

These sources are starting points, not a substitute for checking the latest consolidated law, local funding call and professional advice.

- Romanian Sports Law no. 69/2000 – club types, nonprofit sports clubs and public funding framework. Search result with relevant provisions: https://legislatie.juridice.ro/act/0f78946a6a2f and https://legislatie.juridice.ro/act/087471d424e3
- EU Markets in Crypto-Assets Regulation (MiCA), Regulation (EU) 2023/1114: https://eur-lex.europa.eu/eli/reg/2023/1114/oj
- EU Commission digital finance / MiCA information: https://finance.ec.europa.eu/digital-finance/crypto-assets_en
- ESMA crypto-assets information and publications: https://www.esma.europa.eu/ and https://www.esma.europa.eu/press-news/esma-news
- Romanian National Agency for Sport: https:// sport.gov.ro/ (verify current institutional name, procedures and contact details)
- Romanian National Integrity Agency / public procurement and local authority rules should be checked where relevant.

**Important:** This repository is a planning template. Romanian sports, association, tax, labour, child protection, data protection, public finance, state-aid and crypto-asset rules may change. Obtain current legal advice and verify all official sources before filing or fundraising.
"""
files["LICENSE"] = """MIT License

Copyright (c) 2026 Community Football Club Project contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
"""
files[".gitignore"] = "__pycache__/\\n*.py[cod]\\n.env\\n.venv/\\n.DS_Store\\n"
for name, content in files.items():
    p=root/name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
# execute and validate budget
import subprocess
run=subprocess.run(["python", str(root/"src/budget_summary.py")], capture_output=True, text=True)
print(run.stdout)

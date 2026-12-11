# B2 cold storage

Passages moved out of Part II on 2026-11-16 because they re-argue the idea or
the state of the art instead of describing HOW the objectives are reached
(PI decision). Full pre-refocus B2: `B2-before-methodology-refocus-2026-11-16.md`.

### §1 Openness (Part I states openness and W3C sharing; groups are named per WP)

**Openness.** We release all software as open source under a
permissive licence, submit all specifications to the W3C groups that
maintain the protocols islands build on, or to their successors (Linked
Web Storage WG, Social Web WG and CG, Verifiable Credentials and
Federated Identity WGs, Web of Things WG, Autonomous Agents on the Web
CG; RFC 9518 advises reusing such proven mechanisms), publish open
access, and publish all benchmark harnesses and datasets that are not
legally restricted alongside the papers.

### WP1 stakeholder analysis: platform licensing / Reddit (motivation)

For platforms, the analysis also covers
licensing of content to AI model providers as a new incentive to close
access, as in Reddit's move to a primarily logged-in experience after
AI answers cut its search referrals (Reddit 2026).

### WP1 stakeholder access (moved to §3 Feasibility, first bullet)

The analysis builds on
our published platform-transparency and DSA data-access work, on the
PI's seat on the European VLOP-auditing oversight board, and on our
working relationship with the ODI through CoCoDa. For the
legacy-industry class, which is otherwise the hardest to recruit, the
PI's role in a 33-partner Chips JU consortium of semiconductor,
edge-platform, and system-integration vendors provides named
interviewees (§3).

### WP1 business analysis: micropayment history

Earlier micropayment schemes failed in
part on transaction costs (Szabo 1999), and current schemes rest on
usage that AI companies report themselves;

### WP2 Table: narrower link class

| *Live/Subscription Link* | narrower | notification when the held version is superseded | WebSub-style hub per island |

### WP2 Table: narrower link class

| *Personalized/Disclosed Link* | narrower | resolution varies by requester, with the criteria disclosed | disclosed-filter design; counterpart to undisclosed platform curation |

### WP2 economic cost: precedents (transcopyright, insight economy)

Transcopyright (Nelson 1997) set the terms of reuse in this
way, and current data-economy proposals set the terms of derived
insights in the same way;

### WP3 positioning: Clark tussle, Plutarch

**Positioning.** Network architecture faced the same question one
layer below. Clark et al. argued that an Internet embedded in society
must leave room for the *tussle* between stakeholders with conflicting
interests, and proposed design for change and controlled transparency
as its tenets (Clark et al. 2003; Clark et al. 2005). Plutarch argued
for heterogeneous network contexts joined by translating functions at
their borders (Crowcroft et al. 2003). These positions state
principles on the network layer that mirror the issues we highlight on
the application layer of the World Wide Web, but they concern packets
and network addresses rather than references and information
resources. WP3 carries the idea of translating functions at borders
over to references and their guarantees.

### WP4 positioning: re-decentralization, Solid, data spaces, Bluesky, EU data law, usage control

**Positioning.** Today’s re-decentralization efforts relocate
*control* and leave *addressability* as it was. Solid's pods keep
location-addressed, mutable resources (Sambra et al. 2016), and data
spaces relocate contracts and governance (Otto et al. 2022). Federated
social media behaves similarly: *ActivityPub* distributes servers but
keeps posts location-addressed and mutable (Lemmer-Webber et al.
2018), and Bluesky's *AT Protocol* signs and content-addresses each
user's repository (Kleppmann et al. 2024) but leaves references
between posts unverified and offers one fixed set of guarantees to all
communities. In the regulatory space, EU data law follows the same
line: the Data Act and the portability rights of the GDPR and the DMA
move *copies of data* between holders. The Solid deployments that
implement them (cf. our own: Bekavac 2026; Seiling et al. 2026) leave
references location-addressed. However, raw-data transfer cannot
sustain a market, hence we have recently seen proposals of trading
*purpose-bound data derivations* whose terms limit their shelf life
and use (Verborgh 2025). Usage control has been formalized (Park and
Sandhu 2004; Pretschner et al. 2006), and sticky policies bind such
terms to the data (Pearson and Casassa-Mont 2011), but there is today
no reference layer that could name such a derivation, pin it to a
version, and carry the applicable terms. RFC 9518 explains why open
specifications alone do not prevent centralization, and we adopt the
design-level mitigations it lists (Nottingham 2023).

### T4.2 SMPC history (deployments now cited in §3 only)

SMPC has been
deployed for single, fixed functions since the Danish sugar-beet
auction (Bogetoft et al. 2009) and in Estonian government statistics
(Bogdanov et al. 2016), and general-purpose protocols and
implementations such as SPDZ (Damgård et al. 2012) and MP-SPDZ
(Keller 2020) make arbitrary circuits practical. We build on MP-SPDZ
and contribute what these systems lack:

### T4.2 DFA Art. 34 (long version)

EU law is beginning to ask for
such references: the Digital Fairness Act that the Commission proposed
in November 2026 lets courts order traders to disclose evidence on how
an online interface was designed and how it affected consumers, while
protecting trade secrets (COM(2026) 1100, Art. 34). A Cryptographic
Link lets the court check a figure computed over the trader's data
without receiving the data, and we include such a disclosure among
the T4.2 test cases.

### T4.3 DFA Art. 26 (long version)

The Digital
Fairness Act proposal sets out the same arrangement for agents that
conclude contracts for consumers (COM(2026) 1100, Art. 26): on first
use, the consumer chooses whether to confirm every contract, only
contracts within a maximum price and time limit, or none, and the
agent and its provider may identify themselves through the European
Business Wallet or the EUDI wallet. We take these choices as an
evaluation scenario and test whether a delegation credential encodes
them so that a trader's island can check them at the border.

### WP5 Island L partners (moved to §3 Institutional feasibility)

Our partner is Prof. Tamò-Larrieux (Lausanne), and Island L docks onto the PI's running SNSF CoCoDa and *Access to Justice* projects. Matti Schneider (Open Terms Archive), whose archive records the terms and DSA reports of digital services and which the European Commission's DSA enforcement team uses, is a potential partner: Island L would let providers publish these documents as signed, versioned records that the archive no longer has to reconstruct **[TODO: confirm with M. Schneider]**.

### WP5 Island M: Ethical Web Principles quote (motivation)

This answers the W3C's Ethical Web Principles, which state that "the
public needs verifiable source and context information to recognize
trustworthy web publishers and content" (Appelquist et al. 2024).

### §3 Dean / commitment (Part I states 50% commitment)

The PI stepped down as Dean in February 2026 to refocus on
research, which frees the time that the ≥40% commitment requires.

### References no longer cited in Part II

- Reddit, Inc. Q3 2026 earnings call, 29 October 2026 (transcript: The Motley Fool, 30 October 2026); TechCrunch, 29 October 2026.
- Szabo. Micropayments and mental transaction costs. *2nd Berlin Internet Economics Workshop*, May 1999.
- Clark, Sollins, Wroclawski, Faber. Addressing reality: An architectural response to real-world demands on the evolving Internet. *ACM SIGCOMM FDNA '03*, 247–257, 2003. doi:10.1145/944759.944761
- Clark, Wroclawski, Sollins, Braden. Tussle in cyberspace: Defining tomorrow's Internet. *IEEE/ACM Transactions on Networking* 13(3):462–475, 2005. doi:10.1109/TNET.2005.850224
- Crowcroft, Hand, Mortier, Roscoe, Warfield. Plutarch: An argument for network pluralism. *ACM SIGCOMM FDNA '03*, 258–266, 2003. doi:10.1145/944759.944763
- Kleppmann, Frazee, Gold, Graber, Holmgren, Ivy, Johnson, Newbold, Volpert. Bluesky and the AT Protocol: Usable decentralized social media. *ACM CoNEXT Workshop on the Decentralization of the Internet (DIN '24)*, 1–7, 2024. doi:10.1145/3694809.3700740
- Lemmer-Webber, Tallon, Shepherd, Guy, Prodromou. *ActivityPub.* W3C Recommendation, 23 January 2018.
- Otto, ten Hompel, Wrobel (eds.). *Designing Data Spaces: The Ecosystem Approach to Competitive Advantage.* Springer, 2022. doi:10.1007/978-3-030-93975-5
- Park, Sandhu. The UCON_ABC usage control model. *ACM Transactions on Information and System Security* 7(1):128–174, 2004. doi:10.1145/984334.984339
- Pearson, Casassa-Mont. Sticky policies: An approach for managing privacy across multiple parties. *IEEE Computer* 44(9):60–68, 2011. doi:10.1109/MC.2011.225
- Pretschner, Hilty, Basin. Distributed usage control. *Communications of the ACM* 49(9):39–44, 2006. doi:10.1145/1151030.1151053
- Sambra, Mansour, Hawke, Zereba, Greco, Ghanem, Zagidulin, Aboulnaga, Berners-Lee. Solid: A platform for decentralized social applications based on linked data. Technical report, MIT CSAIL and QCRI, 2016.
- Seiling, Stein, Mayer, Bekavac. A Solid research infrastructure leveraging DMA data portability. 2026. **[TODO: venue]**
- Verborgh. Inside the insight economy. ruben.verborgh.org, 12 August 2025.
- Appelquist, Beeman, Guy (eds.). *Ethical Web Principles.* W3C Statement, 12 December 2024.
- Bekavac. From data portability to data control: Making regulation technically real. *4th Solid Symposium*, London, 2026.

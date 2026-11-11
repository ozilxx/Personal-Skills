# Notes Library — Pre-written Formal Paragraphs & Verified Code Citations

Copy these verbatim into the document when the relevant scenario applies.

**Every citation in this file has been verified against the published code.**
Two kinds of blocks appear below:

- **"Quote"** — official code text, reproduced verbatim (short extracts).
- **"Requirement"** — the code's requirement stated faithfully with its exact
  section/table number (used where reproducing long code text verbatim is not
  practical). Both are styled the same way in the Word file (italic gray,
  9 pt, left border).

**Never add sentences of your own inside a quote/requirement block.** Design
commentary belongs in the body paragraphs or the em-dash notes, clearly the
design team's voice — never attributed to a code.

Editions cited: NFPA 13 (2025), NFPA 14 (2024), NFPA 20 (2025), NFPA 10
(2026), NFPA 2010 (2025), SBC 2024 series (ICC 2021-aligned), ASHRAE 62.1
(2025), ASHRAE 90.1 (2025). If the project AHJ enforces a different edition,
adjust the edition year and re-verify the section number with the user.

The leading "—" em-dash is part of the standard note style for notes.

---

## HAP Rule-of-Thumb Disclaimer (HVAC Section 3.3)

Use this when cooling loads are estimated by Rule of Thumb at Concept stage.
Place immediately below the Zone-by-Zone cooling load table. (Design-team
note — not a code quote.)

> — All cooling load values presented in the above schedule represent preliminary
> estimates based on rule-of-thumb methodology, as appropriate for the Concept Design
> stage. Final cooling loads, equipment capacities, and system sizing shall be
> determined through detailed energy simulation using HAP (Hourly Analysis Program)
> software in accordance with the ASHRAE Handbook — Fundamentals (2025), Chapter 18
> (Radiant Time Series method), to be completed at the Detailed Design stage prior
> to equipment procurement and selection.

## HAP ±25% Variance Note (HVAC Section 3.3)

Use this directly after the HAP disclaimer note above. (Design-team note.)

> — It should be noted that the preliminary cooling load values presented herein are
> subject to revision upon completion of the detailed HAP (Hourly Analysis Program)
> energy simulation. Final calculated loads may deviate from the values indicated
> above by a margin of up to ±25%, subject to actual building envelope performance,
> occupancy patterns, and climatic data inputs applied during the detailed design stage.

## IT & Electrical Rooms Split Unit Footnote (HVAC Section 3.3)

Use this if IT Room and/or Electrical Room appear in the cooling load table.
(Design-team note.)

> — IT Room and Electrical Room are each served by two (2) dedicated Split Units.
> Cooling load values shown represent the total capacity per room, to be distributed
> across the two units.

---

## Upright Sprinklers Above Suspended Ceiling (Fire Section 3.1)

Use in System Type subsection. (First paragraph is design-team text.)

> In addition to the pendent sprinklers installed at the ceiling level throughout
> occupied spaces, upright sprinklers shall be provided within the concealed space
> above the suspended ceiling where combustible construction elements or combustible
> materials are present, so that both the occupied space and the concealed plenum
> are protected in accordance with NFPA 13.

Followed by this verified citation (italic gray quote block):

> NFPA 13 (2025), Section 9.2.1 — Concealed spaces constructed of or containing
> exposed combustible construction, or containing exposed combustible materials,
> shall be protected by sprinklers, except where one of the conditions of Sections
> 9.2.1.1 through 9.2.1.8 applies (e.g., noncombustible or limited-combustible
> concealed spaces with minimal combustible loading, small enclosed spaces, or
> spaces filled with noncombustible insulation). [Requirement]

---

## Aerosol Suppression Note for IT/Electrical (Fire Section 2.2)

Use in Hazard Classification section after the hazard table (where IT/Electrical
appear as Special Hazard). (First paragraph is design-team text.)

> The IT and Electrical Rooms shall be protected by a dedicated Fixed Aerosol
> Fire-Extinguishing System (Special Hazard Suppression) in lieu of the conventional
> wet-pipe sprinkler system, owing to the presence of energized electrical and
> electronic equipment for which water-based suppression is not appropriate. The
> Aerosol system shall be designed to deliver the required extinguishing
> concentration upon detection, with full coverage of the protected enclosure volume.

Followed by this verified citation (italic gray quote block):

> NFPA 2010, Section 1.1.1 — Scope: "This standard contains the requirements for
> the design, installation, operation, testing, and maintenance of condensed and
> dispersed aerosol fire-extinguishing systems for total flooding applications."
> [Quote]

---

## Portable Fire Extinguishers Intro (Fire Section 6)

(Design-team text.)

> Portable fire extinguishers shall be installed throughout the facility in
> accordance with NFPA 10 and SBC 801 Section 906, complementing the fixed fire
> protection systems described in the preceding sections. Extinguishers shall be
> selected and positioned based on the hazard classification and equipment type
> within each protected area, and shall be readily accessible to building occupants
> and Civil Defense personnel.

Followed by these verified citations (italic gray quote blocks):

> NFPA 10 (2026), Table 6.2.1.1 — For Light Hazard occupancies: minimum rated
> single extinguisher 2-A; maximum floor area per unit of A: 3,000 ft² (279 m²);
> maximum floor area per extinguisher: 11,250 ft² (1,045 m²); maximum travel
> distance to extinguisher: 75 ft (22.9 m). [Requirement]

> NFPA 10 (2026), Section 6.4.1 — "Fire extinguishers with Class C ratings shall
> be required where energized electrical equipment can be encountered." This
> applies to the Electrical Room, IT Room, and similar enclosures; the
> extinguishing agent shall be electrically nonconductive. [Quote + application]

> NFPA 10 (2026), Section 6.1.3.8 — Fire extinguishers having a gross weight not
> exceeding 40 lb (18.14 kg) shall be installed so that the top of the extinguisher
> is not more than 5 ft (1.53 m) above the floor; the clearance between the bottom
> of a hand portable extinguisher and the floor shall be not less than 4 in.
> (102 mm). [Requirement]

> SBC 801 (2024), Section 906.2 — "Portable fire extinguishers shall be selected,
> installed and maintained in accordance with this section and NFPA 10." [Quote]

---

## Sprinkler Most Remote Area Justification (Fire Section 3.3)

(Design-team text — fill [N].)

> The design team has elected to apply the most remote area criteria, resulting in
> a design basis of [N] sprinkler heads. This conservative approach ensures that the
> hydraulically most demanding area of the building is fully covered and represents
> sound engineering practice in line with Civil Defense requirements in KSA.

## Fire Pump Capacity Note (Fire Section 4.1)

(Design-team text — fill [X], [Y].)

> Note: A pump capacity of [X] gpm has been applied as a design margin, selecting the
> nearest standard pump size above the calculated demand of [Y] gpm. This conservative
> approach provides system flexibility and ensures compliance under variable demand
> conditions.

## Fire Storage Tank Duration Note (Fire Section 4.2)

(Design-team text — fill [N], [X], [V], [V_m3].)

> Note: The design team has applied a duration of [N] minutes ([2× / 1×] the
> 30-minute minimum for Light Hazard occupancies per NFPA 13 (2025) Table 19.2.3.1.2)
> in conjunction with the conservative pump capacity of [X] gpm. This results in a
> tank volume of [V] US gallons (≈ [V_m3] m³). This conservative sizing approach is
> consistent with Saudi Civil Defense practice and provides an adequate safety margin
> for this occupancy type.

---

## Verified Code Citations (used throughout)

These are inserted under their related sections (italic, gray, 9 pt quote
blocks). Bracketed values are placeholders to fill from the user's inputs.

### Fire — System Type / Wet Pipe Definition (Sec 3.1)

> NFPA 13 (2025), Section 3.3 (Definitions) — Wet Pipe Sprinkler System: "A
> sprinkler system employing automatic sprinklers attached to a piping system
> containing water and connected to a water supply so that water discharges
> immediately from sprinklers opened by heat from a fire." [Quote]

### Fire — Hazard Classification (Sec 2.2)

> NFPA 13 (2025), Section 4.3.2 — Light Hazard Occupancies: "Light hazard
> occupancies shall be defined as occupancies or portions of other occupancies
> where the quantity and/or combustibility of contents is low and fires with
> relatively low rates of heat release are expected." Annex A.4.3.2 lists typical
> examples, including educational occupancies, offices, and similar institutional
> uses. [Quote]

> SBC 201 (2024), Section 305.1 — Educational Group E: occupancy includes, among
> others, the use of a building or structure, or a portion thereof, by six or more
> persons at any one time for educational purposes through the 12th grade.
> [Requirement]

> SBC 201 (2024), Section 305.2 — Group E day care facilities: includes buildings
> and structures or portions thereof occupied by more than five children older than
> 2½ years of age who receive educational, supervision or personal care services
> for fewer than 24 hours per day. [Requirement]

### Fire — Sprinkler Design Density (Sec 3.2)

> NFPA 13 (2025), Section 19.2.3.1.1 and Table 19.2.3.1.1 — Single-Point Design
> Criteria: for Light Hazard occupancies, the minimum design density is
> 0.10 gpm/ft² (4.1 mm/min) applied over a design area of 1,500 ft² (139 m²).
> [Requirement. Note: the density/area curves of pre-2022 editions were replaced
> by single-point design criteria for new systems; the 2025 edition removed the
> curves entirely.]

### Fire — Sprinkler Coverage & Count (Sec 3.3)

> NFPA 13 (2025), Table 10.2.4.2.1(a) — the maximum protection area of coverage
> per standard spray pendent/upright sprinkler in Light Hazard occupancies is
> 225 ft² (20.9 m²), with a maximum spacing of 15 ft (4.6 m). [Requirement]

> NFPA 13 (2025), Section 19.2.3.1.1 and Chapter 28 (Plans and Calculations) —
> the hydraulic design area shall represent the hydraulically most demanding area
> of sprinkler operation; the minimum number of sprinklers in the design area is
> obtained by dividing the design area by the protection area per sprinkler.
> [Requirement]

> SBC 801 (2024), Section 903.3.1.1 — "Where the provisions of this code require
> that a building or portion thereof be equipped throughout with an automatic
> sprinkler system in accordance with this section, sprinklers shall be installed
> throughout in accordance with NFPA 13 except as provided in Sections 903.3.1.1.1
> and 903.3.1.1.2." [Quote]

### Fire — Water Supply & Storage Tank Duration (Sec 4.2)

> NFPA 13 (2025), Table 19.2.3.1.2 — minimum water supply duration: Light Hazard —
> 30 minutes; Ordinary Hazard — 60 to 90 minutes; Extra Hazard — 90 to 120 minutes.
> The water supply shall be capable of meeting the demand of the hydraulically
> calculated design area for the required duration. [Requirement]

> SBC 801 (2024), Section 507.1 — "An approved water supply capable of supplying
> the required fire flow for fire protection shall be provided to premises upon
> which facilities, buildings or portions of buildings are hereafter constructed
> or moved into or within the jurisdiction." [Quote]

### Fire — Hose Cabinets (Sec 5)

> SBC 801 (2024), Section 905.5 — "Class II standpipe hose connections shall be
> accessible and shall be located so that all portions of the building are within
> 30 feet (9144 mm) of a nozzle attached to 100 feet (30 480 mm) of hose." [Quote]

> NFPA 14 (2024), Section 7.3.3.1 — Class II systems shall be provided with
> 1½ in. (40 mm) hose stations located so that all portions of each floor level of
> the building are within 130 ft (39.7 m) of a hose connection. [Requirement]

> NFPA 14 (2024), Section 7.3.1 — hose connections and hose stations shall be
> located not less than 3 ft (0.9 m) and not more than 5 ft (1.5 m) above the
> floor, measured to the center of the valve. [Requirement]

### Fire — Pump Room (Sec 7)

> SBC 801 (2024), Section 913.1 — where provided, fire pumps shall be installed in
> accordance with Section 913, SBC 201, and NFPA 20. [Requirement]

> SBC 801 (2024), Section 913.2 — rooms where fire pumps are located shall be
> separated from all other areas of the building by fire-rated construction in
> accordance with SBC 201. [Requirement]

> NFPA 20 (2025), Section 4.14.1.1 and Table 4.14.1.1.2 — fire pump units shall be
> located in rooms separated from the remainder of the building: in non-sprinklered
> buildings, by 2-hour fire-rated construction (or a pump house located at least
> 50 ft / 15.3 m from the protected building); in fully sprinklered buildings, by
> 1-hour fire-rated construction (2-hour for high-rise buildings). Section 4.14
> further requires the pump room to provide adequate space and clearance for
> equipment service, protection of equipment from water damage, ventilation, and
> floor drainage away from critical equipment. [Requirement]

### HVAC — System Selection (Sec 2.1)

> ASHRAE 90.1 (2025), Section 6.4.1.1 — mechanical cooling equipment shall meet or
> exceed the minimum efficiency requirements of the tables of Section 6.8.1,
> including the tables for electrically operated variable-refrigerant-flow (VRF)
> air conditioners and VRF/applied heat pumps, rated in accordance with
> AHRI 1230. [Requirement]

> SBC 501 (2024), Section 312.1 — "Heating and cooling system design loads for the
> purpose of sizing systems, appliances and equipment shall be determined in
> accordance with the procedures described in the ASHRAE/ACCA Standard 183.
> Alternatively, design loads shall be determined by an approved equivalent
> computation procedure, using the design parameters specified in Chapter 3."
> [Quote]

### HVAC — Cooling Load Methodology (Sec 3.1)

> ASHRAE Handbook — Fundamentals (2025), Chapter 18 — Nonresidential Cooling and
> Heating Load Calculations: the Radiant Time Series (RTS) method is the
> recommended procedure for detailed cooling load calculations. [Requirement]

(For the Concept-stage rule-of-thumb justification, use the HAP disclaimer note
at the top of this file — that is design-team language, not a code quote.)

### HVAC — Ventilation (Sec 4.1)

> ASHRAE 62.1 (2025), Section 6.2 (Ventilation Rate Procedure) — the breathing-zone
> outdoor airflow for each zone shall be calculated as Vbz = Rp·Pz + Ra·Az
> (Equation 6-1), with the people outdoor air rate (Rp) and area outdoor air rate
> (Ra) taken from Table 6-1. For educational classrooms (ages 5–8): Rp = 10
> cfm/person and Ra = 0.12 cfm/ft²; for day care (through age 4): Rp = 10
> cfm/person and Ra = 0.18 cfm/ft². [Requirement]

> SBC 501 (2024), Sections 403.2 and 403.3 with Table 403.3.1.1 — the minimum
> outdoor airflow rate shall be determined in accordance with Section 403.3, using
> the occupancy-based ventilation rates of Table 403.3.1.1 (consistent with
> ASHRAE 62.1). [Requirement]

Design note placed after the ventilation quotes (em-dash note style):

> — The outdoor-air fraction of [20]% applied at this Concept stage is a design
> assumption. The outdoor air actually delivered to each zone shall be verified
> against the breathing-zone outdoor airflow calculation of ASHRAE 62.1 (2025),
> Section 6.2 during the detailed design stage, prior to equipment selection.

### HVAC — VRF + Fresh Air AHU (Sec 4.3)

(Design-team text — no code is quoted here because no single code section
describes this configuration.)

> The dedicated Fresh Air AHU shall deliver the minimum outdoor air quantity
> required by ASHRAE 62.1 (2025), Section 6.2 to each occupied zone, while the VRF
> indoor units handle the zone recirculation and thermal loads. The combined
> system shall collectively satisfy the zone ventilation requirements of
> ASHRAE 62.1 and the thermal comfort requirements of ASHRAE 55, and the VRF
> equipment shall comply with the minimum efficiencies of ASHRAE 90.1 (2025),
> Section 6.8.1.

### HVAC — Rooftop Equipment (Sec 5.1)

> SBC 501 (2024), Section 306.5 — mechanical equipment and appliances installed on
> roofs or elevated structures requiring service shall be provided with a permanent
> approved means of access. [Requirement]

Design note (em-dash note style):

> — Outdoor units shall be installed with the manufacturer's required clearances
> for airflow and serviceability, and shall be mounted on vibration isolators to
> prevent transmission of noise and vibration to occupied spaces. Final locations
> are subject to structural and architectural coordination.

### HVAC — Outdoor Air Intake (Sec 5.2)

> ASHRAE 62.1 (2025), Section 5.5 and Table 5-1 — outdoor air intakes shall be
> located so that the separation distance to each potential contaminant source is
> not less than the minimum listed in Table 5-1 (or as determined by the
> calculation method introduced in the 2025 edition) — e.g., 3 m (10 ft) from
> toilet/general building exhaust outlets and plumbing vents, and 4.5 m (15 ft)
> from significantly contaminated exhaust. [Requirement]

### Plumbing — Min Fixtures (Sec 2.1)

> SBC 701 (2024), Section 403.1 and Table 403.1 — the minimum number of plumbing
> fixtures shall be provided per Table 403.1. For Educational (Group E)
> occupancies: 1 water closet per 50 occupants, 1 lavatory per 50 occupants,
> 1 drinking fountain per 100 occupants, and 1 service sink. [Requirement]

### Plumbing — Fixture Unit Method (Sec 3.1)

> SBC 701 (2024), Section 604 and Appendix E — the water distribution system shall
> be sized for the peak demand. Appendix E assigns water supply fixture unit
> (WSFU) values per fixture (Table E103.3(2)) and converts the total WSFU load to
> a design flow rate using Hunter's probability curve (Table E103.3(3)), with
> separate demand curves for flush-tank and flushometer-valve systems.
> [Requirement]

> UPC (2024), Section 610.3 and Table 610.3 — water supply fixture units (WSFU)
> per fixture for water pipe sizing; systems employing flushometer valves are
> sized in accordance with Section 610.10. [Requirement — cross-reference where
> UPC governs]

### Plumbing — Daily Demand (Sec 3.3)

(Design-basis note — em-dash note style. There is NO SBC/IPC table of per-capita
daily consumption; do not attribute these rates to a code.)

> — The daily water demand has been estimated using per-capita consumption rates
> of [50] L/child/day and [100] L/staff/day. These are preliminary design values
> based on established engineering practice for educational facilities in the
> region and shall be confirmed with the local water authority during the detailed
> design stage.

### Plumbing — Storage Tank (Sec 4.1)

(Design-basis note — em-dash note style. The 1.5 factor is regional municipal
practice, not an SBC clause; do not cite it as code text.)

> — The potable water storage tank has been sized at the calculated daily demand
> plus an emergency reserve of 50% (safety factor 1.5), consistent with prevailing
> municipal practice in KSA for facilities subject to network supply interruption.
> The required reserve and tank configuration shall be confirmed with the local
> municipality (Amanah) and water authority during detailed design.

### Plumbing — Tank Location (Sec 4.2)

(Design-team text.)

> The water storage tank shall be located so as to be accessible for inspection,
> cleaning, and maintenance, protected from contamination and extreme temperature,
> and coordinated with the architectural and structural design. The final location
> shall be submitted for review as part of the plumbing permit application.

### Plumbing — Drainage (Sec 5.1)

> SBC 701 (2024), Section 710.1 and Table 710.1(1) — the size of the building
> drain and its branches is determined by the total drainage fixture unit (DFU)
> load. A 100 mm (4 in.) building drain accommodates up to 180 DFU at a 1% slope
> (1/8 in./ft) and up to 216 DFU at a 2% slope (1/4 in./ft). [Requirement]

> SBC 701 (2024), Section 704.2 — the size of the drainage piping shall not be
> reduced in the direction of flow. [Requirement]

> SBC 701 (2024), Table 704.1 — minimum slope of horizontal drainage piping:
> 2½ in. (65 mm) and smaller — 1/4 in./ft (2%); 3 in. to 6 in. (80–150 mm) —
> 1/8 in./ft (1%); 8 in. (200 mm) and larger — 1/16 in./ft (0.5%). [Requirement]

> UPC (2024), Section 708.1 — where the UPC governs, horizontal drainage piping
> shall be run with a uniform slope of not less than 1/4 in./ft (2%); piping
> 4 in. (100 mm) and larger may have a slope of not less than 1/8 in./ft (1%)
> where first approved by the Authority Having Jurisdiction. [Requirement —
> cross-reference where UPC governs; note this is stricter than SBC 701]

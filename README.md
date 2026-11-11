# Antigravity Skills

A collection of custom skills for Google Antigravity (AGY), covering MEP engineering design automations, AI prompt optimization, and writing refinement.

---

## Included Skills

| Skill | Description |
| :--- | :--- |
| **`47`** | Turn any rough prompt, half-formed idea, or task description into a finished, ready-to-send prompt optimized for Opus 4.7 (with adaptive thinking) inside the chat app. |
| **`bodr-file-generating`** | Generates a complete, formal MEP Basis of Design Report — BODR (Word `.docx`) covering Fire Protection, HVAC, and Plumbing & Drainage for building projects in KSA / GCC / MENA. |
| **`humanizer`** | Remove signs of AI-generated writing from text to make it sound natural, concise, and human-written based on Wikipedia's guide. |
| **`mep-boiler-load`** | Domestic hot water heater (boiler / calorifier) load and storage sizing from fixture counts (ASHRAE / ASPE method) as an Excel report. |
| **`mep-pipe-takeoff`** | Pipe take-off (quantity survey of diameters + lengths) of a single-line plumbing water supply drawing (DXF/DWG, cold + hot, PPR/HDPE) into Excel. |
| **`mep-project-orchestrator`** | Turns a new MEP design/consulting project into an organized, scheduled ClickUp project and deliverable-driven completion strategy. |
| **`mep-pump-calcs`** | Water supply pump calculations (lifting/transfer pump and booster pump flow, head, velocity, motor kW) in professional Excel sheets. |
| **`water-routing`** | Single-line plumbing water supply routing (cold/hot, optional return) drawn into a building DXF/DWG floor plan. |

---

## Installation & Sync on Any PC

### 1. One-Command Setup
To clone and install all skills directly into your global Antigravity configuration directory, run the following in PowerShell:

```powershell
git clone https://github.com/ozilxx/antigravity-skills.git "$HOME\.gemini\config\skills"
```

### 2. Update Existing Skills
To pull the latest updates to your skills:

```powershell
git -C "$HOME\.gemini\config\skills" pull
```

---

## Raw `.skill` Archives
Original `.skill` archive packages are backed up as binary assets under the GitHub Releases section of this repository.

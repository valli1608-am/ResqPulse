# 🚑 ResqPulse: A LifeLine

**Hackathon Theme:** Emergency care that saves crash victims  
**Road Users Protected:** Two-Wheeler Riders & Four-Wheeler Occupants (Highways & Rural Corridors)

---

## 1. Theme and Problem
Every year, over 1.5 Lakh people lose their lives in road crashes in India, with many fatalities occurring during the pre-hospital "Golden Hour" due to delayed ambulance dispatch, uncoordinated blood availability, and victims being taken to clinics that lack emergency surgical or CT facilities. ResqPulse addresses the **Post-Crash Care & Golden-Hour Trauma Response** theme by replacing slow, single-point alerts with synchronized emergency mobilization.

---

## 2. Solution Overview
ResqPulse is a deterministic trauma-triage and split-resource emergency dispatch prototype designed to close India's pre-hospital Golden Hour gap. Instead of treating crash response as a single GPS alert, ResqPulse synchronizes **108 ALS ambulance routing**, **e-RaktKosh cold-chain O-Negative blood mobilization**, and **Hospital ER pre-arrival surgical preparation** in parallel before the patient reaches the hospital.

**Who uses it:**
- **108 / 112 Dispatch Control Rooms:** Automated triage, escalation tracking, and highway patrol coordination.
- **Level-1 Trauma Centres & ER Teams:** Pre-arrival surgical and Rapid CT readiness alerts.
- **Blood Banks (e-RaktKosh Network):** Parallel cold-chain O-Negative courier dispatch.

---

## 3. How It Works (Architecture & Key Capabilities)

```text
Crash Telemetry (Δv, G-force, GPS)
        │
        ▼
[Edge & Cloud Safeguards]
  ├── Low-Battery & Sub-3G Pothole Filter
  ├── 3-Layer Cloud Dead-Man's Switch
  └── 160-Byte Offline 2G SMS Fallback
        │
        ▼
[Biomechanical Risk Triage Engine]
        │
        ├──► Track 1 (Patient): 108 ALS Ambulance ──► Capability-Matched Level-1 Trauma Centre
        │         └── 20s SLA Auto-Escalation to State 108/112 Supervisor & Highway Patrol
        │
        └──► Track 2 (Blood): e-RaktKosh Cold-Chain Courier (O-Negative PRC)
                  └── Freshness Check (>6h timestamp triggers 1-tap verification ping)

Biomechanical Risk Triage: Maps impact velocity change ($\Delta v$), peak deceleration ($G$-force), vehicle type, and impact vector to clinical resource requirements (Trauma OT, Neurosurgeon, Rapid CT, and O-Negative Packed Red Cells).

Split-Resource Parallel Dispatch:Track 1 (Patient): Dispatches a 108 ALS ambulance directly to a capability-matched Level-1 Trauma Centre (bypassing primary clinics lacking CT/OT).

Track 2 (Blood): Simultaneously dispatches an e-RaktKosh cold-chain courier so universal donor blood arrives ahead of the patient.

20-Second SLA Auto-Escalation: Automatically escalates unacknowledged alerts to the Central State 108/112 Dispatch Supervisor and Highway Patrol if a local ambulance fails to accept within 20 seconds.

Edge-Case & False-Positive Safeguards:
3-Layer Cloud Dead-Man's Switch: Triggers from the last pre-impact cloud heartbeat even if the phone is destroyed on impact.
160-Byte Offline SMS Fallback: Compresses crash coordinates and severity telemetry into a single 2G/GSM SMS packet when 4G/5G mobile data drops on rural highways.
Low-Battery Shutdown Guard: Filters out graceful LOW_BATTERY_SHUTDOWN OS flags and sub-$3\text{G}$ events to prevent false ambulance dispatches.
e-RaktKosh Freshness Check: Flags stale blood-bank stock timestamps ($>6\text{ hours}$) and triggers a 1-tap verification ping.


## 4. Setup and Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/valli1608-am/ResqPulse.git](https://github.com/valli1608-am/ResqPulse.git)
   cd ResqPulse

Bash
pip install -r requirements.txt

Run the Proof of Concept (PoC):

Bash
python -m streamlit run app.py

##5. Data & Components (Built vs. Simulated)
This software PoC uses realistic, simulated datasets to demonstrate end-to-end orchestration without requiring live emergency network credentials:

Telemetry Inputs: Simulated highway crash scenarios (peak G-force, $\Delta v$, impact vector, GPS coordinates, and OS battery/shutdown flags).

Emergency Network: Mocked hospital capability profiles (Level-1 Trauma Centres with CT/OT availability) and simulated e-RaktKosh blood-bank inventory timestamps.
Communications: Simulated 2G/GSM 160-byte SMS fallback packets and 20-second SLA escalation timers.

##6. Results & Current LimitationsWhat was tested:
High-severity highway collision telemetry successfully triggers parallel Track 1 (108 ALS) and Track 2 (e-RaktKosh O-Negative) dispatch logic.Sub-$3\text{G}$ spikes (potholes / hard braking) and graceful LOW_BATTERY_SHUTDOWN flags are cleanly filtered out without triggering false dispatches.Unacknowledged alerts reliably escalate to the supervisor view after the 20-second SLA window.Stale blood-bank timestamps ($>6\text{ hours}$) correctly trigger the freshness warning.
Current limitations:Uses simulated telemetry, SMS fallback, and hospital/blood-bank endpoints rather than live government 108/112 or e-RaktKosh APIs.Biomechanical triage thresholds are rule-based prototypes and will require validation against real-world crash datasets and clinical review before field deployment.

##7. Demo and Pitch Links
Demo Video (1:56): https://1drv.ms/v/c/BD9FC3F260C3D1B6/IQCMiL1Iv23iQYl9uI3C8Tg2ASLaJQb10fON8dbav9xW8LM?e=nXtqvk
Pitch Deck (PDF): https://1drv.ms/b/c/BD9FC3F260C3D1B6/IQD-ZRaebnfWSKbSVxYy21c4AXxoimVcv0ya3VSHw3jm3do?e=aSZ1Nw


## 8. Team (Who Built What)
- **K.N.L.Amrutha Valli ** — *Concept, Prototype & Demo:* Conceived the ResqPulse idea, built the working Proof of Concept (telemetry simulation, dashboard UI, biomechanical risk triage, split-resource dispatch, and escalation logic), and produced the 2-minute demo video.
- **P. Sakshi Sanjana Naga Lakshmi** — *Pitch Deck & Research Support:* Assisted with structuring the problem framing, road safety impact research, and designed the pitch deck.


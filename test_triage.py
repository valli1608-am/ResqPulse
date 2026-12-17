"""
ResqPulse: Deterministic Triage & Edge-Case Verification Suite
Runs 10 boundary test cases covering severe trauma, moderate collisions,
two-wheeler skids, and false-positive suppression guards.
"""

def evaluate_triage(vehicle: str, impact: str, delta_v: float, peak_g: float, low_battery_flag: bool = False) -> dict:
    if low_battery_flag or peak_g < 3.0:
        return {
            "status": "SUPPRESSED",
            "triage": "GREEN",
            "blood_units": 0,
            "requires_ot": False,
            "requires_neuro": False
        }

    if peak_g >= 10.0 or delta_v >= 45.0:
        is_neuro = vehicle == "Two-Wheeler" or impact == "Rollover"
        return {
            "status": "DISPATCH_ACTIVE",
            "triage": "RED",
            "blood_units": 4 if peak_g >= 13.0 else 2,
            "requires_ot": True,
            "requires_neuro": is_neuro
        }

    return {
        "status": "DISPATCH_ACTIVE",
        "triage": "YELLOW",
        "blood_units": 0,
        "requires_ot": False,
        "requires_neuro": False
    }


TEST_CASES = [
    # (Name, vehicle, impact, delta_v, peak_g, low_battery, expected_status, expected_triage, expected_blood)
    ("TC-01: Normal Highway Braking", "Four-Wheeler", "None", 4.5, 1.4, False, "SUPPRESSED", "GREEN", 0),
    ("TC-02: Low-Battery 2% Graceful Shutdown", "Four-Wheeler", "None", 2.0, 1.1, True, "SUPPRESSED", "GREEN", 0),
    ("TC-03: Phone Drop Inside Cabin (Sub-3G)", "Four-Wheeler", "None", 0.5, 2.8, False, "SUPPRESSED", "GREEN", 0),
    ("TC-04: Low-Battery Override on Jolt", "Four-Wheeler", "Frontal", 18.0, 5.2, True, "SUPPRESSED", "GREEN", 0),
    ("TC-05: City Fender-Bender (Lower Yellow Band)", "Four-Wheeler", "Rear-End", 14.0, 3.1, False, "DISPATCH_ACTIVE", "YELLOW", 0),
    ("TC-06: Moderate Side-Swipe (6.1G)", "Four-Wheeler", "Lateral Side-Swipe", 22.0, 6.1, False, "DISPATCH_ACTIVE", "YELLOW", 0),
    ("TC-07: Upper Yellow Boundary (9.9G, Δv 44)", "Four-Wheeler", "Frontal", 44.0, 9.9, False, "DISPATCH_ACTIVE", "YELLOW", 0),
    ("TC-08: High Δv Trigger (46 km/h, 9.2G)", "Four-Wheeler", "Frontal", 46.0, 9.2, False, "DISPATCH_ACTIVE", "RED", 2),
    ("TC-09: Two-Wheeler Highway Skid (16.2G)", "Two-Wheeler", "High-Speed Skid", 52.0, 16.2, False, "DISPATCH_ACTIVE", "RED", 4),
    ("TC-10: Severe Highway Frontal Crash (14.8G)", "Four-Wheeler", "Frontal", 64.0, 14.8, False, "DISPATCH_ACTIVE", "RED", 4),
]


def run_tests():
    passed = 0
    print("=" * 78)
    print("RESQPULSE DETERMINISTIC TRIAGE & EDGE-CASE TEST SUITE")
    print("=" * 78)

    for name, veh, imp, dv, pg, low_bat, exp_status, exp_triage, exp_blood in TEST_CASES:
        out = evaluate_triage(veh, imp, dv, pg, low_bat)
        ok = (
            out["status"] == exp_status
            and out["triage"] == exp_triage
            and out["blood_units"] == exp_blood
        )
        if ok:
            passed += 1
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] {name:<42} -> {out['status']} | {out['triage']} | Blood: {out['blood_units']}U")
        assert ok, f"Assertion failed on {name}: got {out}"

    print("=" * 78)
    print(f"RESULT: {passed}/{len(TEST_CASES)} Deterministic Rule & Edge-Case Assertions Passed (100% Rule Fidelity)")
    print("=" * 78)


if __name__ == "__main__":
    run_tests()
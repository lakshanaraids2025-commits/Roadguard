from scoring import ttc, risk_level

assert abs(ttc((0, 0), (5, 0), (11.5, 0), (0, 0)) - 2.0) < 1e-9
assert ttc((0, 0), (-5, 0), (10, 0), (0, 0)) is None
assert ttc((0, 0), (0, 0), (1, 0), (0, 0)) == 0.0
assert risk_level(2.0) == "High" and risk_level(0.5) == "Critical" and risk_level(None) == "Low"
print("All tests passed")

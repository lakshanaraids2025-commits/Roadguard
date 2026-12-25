"""Near-miss scoring. Positions are in metres, velocities in m/s."""
import math

def ttc(p1, v1, p2, v2, radius=1.5):
    """Seconds until two road users come within `radius`, or None if they will not."""
    px, py = p2[0] - p1[0], p2[1] - p1[1]
    vx, vy = v2[0] - v1[0], v2[1] - v1[1]
    a = vx * vx + vy * vy
    b = 2 * (px * vx + py * vy)
    c = px * px + py * py - radius ** 2
    if c <= 0:
        return 0.0
    d = b * b - 4 * a * c
    if a == 0 or d < 0:
        return None
    t = (-b - math.sqrt(d)) / (2 * a)
    return t if t >= 0 else None

def risk_level(t):
    if t is None or t > 3:
        return "Low"
    if t > 2:
        return "Medium"
    if t > 1:
        return "High"
    return "Critical"

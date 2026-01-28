import math

v = float(input("Initial velocity: "))
angle = float(input("Angle (degrees): "))

g = 9.8
angle_rad = math.radians(angle)

t_flight = (2 * v * math.sin(angle_rad)) / g
h_max = (v**2 * math.sin(angle_rad)**2) / (2 * g)

print("Max height:", h_max)

t = 0
while t <= t_flight:
    h = v * math.sin(angle_rad) * t - (g * t**2) / 2
    print(f"t={t}s, h={h}")
    t += 1
print("Total flight time:", t_flight)
print("Program to calculate projectile motion.")


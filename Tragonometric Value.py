import math

# Input angle in degrees
angle = float(input())

# Convert degrees to radians
radian = math.radians(angle)

# Calculate trigonometric values
print(f"sin({angle}) = {math.sin(radian):.6f}")
print(f"cos({angle}) = {math.cos(radian):.6f}")
print(f"tan({angle}) = {math.tan(radian):.6f}")
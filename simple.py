import sys

if len(sys.argv) == 4:
    script_name = sys.argv[0]
    p = float(sys.argv[1])
    r = float(sys.argv[2])
    t = float(sys.argv[3])
else:
    script_name = sys.argv[0]
    p, r, t = 10000, 2, 10
    print("No input given... using default values")

si = (p * r * t) / 100

print("Script Name:", script_name)
print("Principal Amount:", p)
print("Rate:", r)
print("Time:", t)
print("Simple Interest:", si)
# Day 02 - Python Conditional Statements
# SafeRoute-SL: Basic Flood Warning System

# Input data
location = "Chava"
rainfall = 150
river_level = 5.25

# Display input information
print("SafeRoute-SL Flood Monitoring System")
print("-------------------------------------")
print("Location:", location)
print("Rainfall:", rainfall, "mm")
print("River Level:", river_level, "m")

# Check flood conditions
if rainfall > 100 and river_level > 5:
    print("WARNING: High flood risk!")

elif rainfall > 100 or river_level > 5:
    print("ALERT: Possible flood risk!")

else:
    print("NORMAL: No immediate flood warning.")

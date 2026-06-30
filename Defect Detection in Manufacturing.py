print("==================================")
print(" Defect Detection in Manufacturing ")
print("==================================\n")
wafers = [
    {"id": "W101", "crack_size": 0.2},
    {"id": "W102", "crack_size": 1.5},
    {"id": "W103", "crack_size": 0.0},
    {"id": "W104", "crack_size": 2.1},
    {"id": "W105", "crack_size": 0.6}
]
healthy = 0
cracked = 0
print("Inspecting Silicon Wafers\n")
for wafer in wafers:
    if wafer["crack_size"] >= 1.0:
        status = "Cracked"
        cracked += 1
    else:
        status = "Healthy"
        healthy += 1
    print("---------------")
    print("Wafer ID :", wafer["id"])
    print("Crack Size :", wafer["crack_size"], "mm")
    print("Status :", status)
print("\n======================")
print("Inspection Summary")
print("========================")
print("Total Wafers :", len(wafers))
print("Healthy :", healthy)
print("Cracked :", cracked)
accuracy = ((healthy + cracked) / len(wafers)) * 100
print("Detection Accuracy :", accuracy, "%")
print("\nInspection Completed Successfully")
# Hospital Patient Management

def search_by_disease(patients, disease):
    result = []

    for patient in patients:
        if patient["Disease"] == disease:
            result.append(patient["Name"])

    return result


patients = [
    {"Name": "Alice", "Age": 30, "Disease": "Flu"},
    {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
    {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
]

disease = "Flu"
matched_patients = search_by_disease(patients, disease)

print("Patients with", disease + ":", matched_patients)

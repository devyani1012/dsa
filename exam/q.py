
class Hospital:

    def __init__(self):
        self.patients = []

    # Add Patient (Enqueue)
    def add_patient(self, pid, name, priority):
        patient = (priority, pid, name)
        self.patients.append(patient)
        self.patients.sort()

        print("Patient added:", name)

    # Display next patient
    def display_next(self):
        if len(self.patients) == 0:
            print("No patients waiting")
        else:
            print("Next patient:", self.patients[0])

    # Remove patient (Dequeue)
    def dequeue(self):
        if len(self.patients) == 0:
            print("Queue is empty")
        else:
            treated = self.patients.pop(0)
            print("Treated patient:", treated)

    # Display all patients
    def display_all(self):
        if len(self.patients) == 0:
            print("No patients waiting")
        else:
            print("Waiting Patients:")
            for p in self.patients:
                print(p)


# Create object
h1 = Hospital()

# Add patients
h1.add_patient(101, "Rahul", 3)
h1.add_patient(102, "Amit", 1)
h1.add_patient(103, "Priya", 2)
h1.add_patient(104, "Sneha", 1)

# Display all patients
h1.display_all()

# Display next patient
h1.display_next()

# Remove treated patient
h1.dequeue()

# Display remaining patients
h1.display_all()

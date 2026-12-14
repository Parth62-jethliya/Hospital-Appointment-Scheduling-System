
class Patient:
    def __init__(self, patient_id, name, age, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease
        self.next = None


class PatientLinkedList:

    def __init__(self):
        self.head = None

    # Insert Patient
    def register_patient(self, patient_id, name, age, disease):

        new_patient = Patient(patient_id, name, age, disease)

        if self.head is None:
            self.head = new_patient

        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new_patient

        print("Patient Registered Successfully!")

    # Display Patients
    def display_patients(self):

        if self.head is None:
            print("No Patient Records Found!")
            return

        temp = self.head

        while temp is not None:

            print("\nPatient ID:", temp.patient_id)
            print("Name:", temp.name)
            print("Age:", temp.age)
            print("Disease:", temp.disease)

            temp = temp.next

    # Search Patient
    def search_patient(self, patient_id):

        temp = self.head

        while temp is not None:

            if temp.patient_id == patient_id:

                print("\nPatient Found!")
                print("Name:", temp.name)
                print("Age:", temp.age)
                print("Disease:", temp.disease)

                return

            temp = temp.next

        print("Patient Not Found!")


# Main Program

patients = PatientLinkedList()

while True:

    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Register Patient")
    print("2. Display Patients")
    print("3. Search Patient")
    print("4. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":

        patient_id = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")
        age = int(input("Enter Age: "))
        disease = input("Enter Disease: ")

        patients.register_patient(
            patient_id, name, age, disease
        )

    elif choice == "2":

        patients.display_patients()

    elif choice == "3":

        patient_id = int(input("Enter Patient ID: "))
        patients.search_patient(patient_id)

    elif choice == "4":

        print("Thank You!")
        break

    else:

        print("Invalid Choice!")

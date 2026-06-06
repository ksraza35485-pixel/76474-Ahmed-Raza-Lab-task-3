class Patient:
    # Constructor to initialize all the patient details
    def __init__(self, bme_name, bme_age, bme_heart_rate, bme_spo2):
        # Using the required bme_ prefix for all attributes
        self.bme_name = bme_name
        self.bme_age = bme_age
        self.bme_heart_rate = bme_heart_rate
        self.bme_spo2 = bme_spo2

    def assessStatus(self):
        # We use a flag to track if anything goes wrong
        bme_is_critical = False
        
        # Checking heart rate limits (< 60 or > 100)
        if self.bme_heart_rate < 60 or self.bme_heart_rate > 100:
            print("Warning: Heart rate is out of range! (", self.bme_heart_rate, "bpm )")
            bme_is_critical = True
            
        # Checking SpO2 limits (< 95%)
        # Separate if statement so BOTH warnings show up if both are bad
        if self.bme_spo2 < 95:
            print("Warning: SpO2 level is too low! (", self.bme_spo2, "% )")
            bme_is_critical = True

        # Deciding final status based on the flag
        if bme_is_critical == True:
            print("Status: Critical")
            return "Critical"
        else:
            print("Status: Stable")
            return "Stable"

    def displayInfo(self):
        print("---------------------------------------")
        print("Patient Name:", self.bme_name)
        print("Age:", self.bme_age)
        print("Heart Rate:", self.bme_heart_rate, "bpm")
        print("Blood Oxygen (SpO2):", self.bme_spo2, "%")
        
        # Calling assessStatus inside displayInfo to print warnings and get the label
        bme_current_status = self.assessStatus()
        print("---------------------------------------")


# --- Testing the code with 3 different patient scenarios ---

# Patient 1: Completely normal values (Should be Stable)
print("Testing Patient 1:")
bme_patient1 = Patient("John Doe", 45, 72, 98)
bme_patient1.displayInfo()
print("\n")

# Patient 2: Just heart rate is abnormal (Should trigger 1 warning and be Critical)
print("Testing Patient 2:")
bme_patient2 = Patient("Alice Smith", 29, 115, 97)
bme_patient2.displayInfo()
print("\n")

# Patient 3: Both heart rate and SpO2 are bad (Should trigger BOTH warnings and be Critical)
print("Testing Patient 3:")
bme_patient3 = Patient("Bob Johnson", 68, 55, 91)
bme_patient3.displayInfo()
print("\n")
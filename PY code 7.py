class HospitalWard:
    def __init__(self, bme_ward_name, bme_total_beds):
        self.bme_ward_name = bme_ward_name
        self.bme_total_beds = bme_total_beds
        
        # Initialise all beds as 'Free' using a simple loop
        self.bme_beds = []
        for bme_i in range(bme_total_beds):
            self.bme_beds.append("Free")

    def admitPatient(self, bme_patient_name):
        bme_found = False
        
        # Loop to search for the first available free bed
        for bme_idx in range(self.bme_total_beds):
            if self.bme_beds[bme_idx] == "Free":
                self.bme_beds[bme_idx] = "Occupied"
                # Display bed number starting from 1
                print(f"Patient {bme_patient_name} admitted to {self.bme_ward_name}. Bed Number assigned: {bme_idx + 1}")
                bme_found = True
                break # Exit loop as soon as a bed is assigned
        
        if not bme_found:
            print(f"Ward Full — cannot admit {bme_patient_name} to {self.bme_ward_name}")

    def dischargePatient(self, bme_bed_number):
        # Convert user's 1-based bed number back to 0-based index
        bme_idx = bme_bed_number - 1
        
        # Nested conditions: First check bed validity, then check occupancy
        if 0 <= bme_idx < self.bme_total_beds:
            if self.bme_beds[bme_idx] == "Occupied":
                self.bme_beds[bme_idx] = "Free"
                print(f"Bed {bme_bed_number} in {self.bme_ward_name} is now successfully discharged and Free.")
            else:
                print(f"Discharge failed: Bed {bme_bed_number} in {self.bme_ward_name} is already free.")
        else:
            print(f"Discharge failed: Bed {bme_bed_number} is an invalid bed number for {self.bme_ward_name}.")


# --- Main Simulation Program ---
if __name__ == "__main__":
    print("=== Initializing Wards ===")
    # Create an ICU ward with space for 2 beds to test full capacity conditions
    bme_ward_icu = HospitalWard("ICU", 2)
    print()

    print("=== Simulation Sequence ===")
    
    # 1. Successful admissions using your patient names
    bme_ward_icu.admitPatient("HAIQA")
    bme_ward_icu.admitPatient("SBGHA")
    print()

    # 2. Attempt to admit MUSA SALAMAT when the ward is already full
    bme_ward_icu.admitPatient("MUSA SALAMAT")
    print()

    # 3. Discharge of a valid bed (Bed 1, where HAIQA was staying)
    bme_ward_icu.dischargePatient(1)
    print()

    # 4. Attempt to discharge that same bed again to show it is already free
    bme_ward_icu.dischargePatient(1)
    print()
    
    # 5. Now that Bed 1 is open, let's successfully admit MUSA SALAMAT
    bme_ward_icu.admitPatient("MUSA SALAMAT")
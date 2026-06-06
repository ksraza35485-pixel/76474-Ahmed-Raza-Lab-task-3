class DosageCalc:
    def __init__(self, bme_w, bme_a, bme_d):
        self.bme_w = bme_w
        self.bme_a = bme_a
        self.bme_d = bme_d

    def computeDose(self):
        bme_dose = self.bme_w * 5
        
        if self.bme_a < 12:
            bme_dose *= 0.70
        elif self.bme_a > 65:
            bme_dose *= 0.80

        if bme_dose > 500:
            bme_dose = 500
            print("Warning: Max 500mg cap applied!")
            
        return bme_dose

    def printPrescription(self):
        bme_final = self.computeDose()
        # Fixed the attribute names here to match the constructor
        print("Drug:", self.bme_d, "| Age:", self.bme_a, "| Wt:", self.bme_w, "kg | Dose:", bme_final, "mg")
        print("-" * 60)


# --- Short Test Cases ---
bme_p1 = DosageCalc(70, 35, "Amoxicillin")
bme_p1.printPrescription()

bme_p2 = DosageCalc(80, 72, "Ibuprofen")
bme_p2.printPrescription()

bme_p3 = DosageCalc(120, 40, "Paracetamol")
bme_p3.printPrescription()

bme_p4 = DosageCalc(160, 8, "Gabapentin")
bme_p4.printPrescription()
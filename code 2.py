class ECGReading:
    def __init__(self, bme_rr, bme_qrs):
        self.bme_rr = bme_rr
        self.bme_qrs = bme_qrs

    def classify(self):
        # Step 1: Check the RR interval for the main rhythm
        # Justification: Exact boundaries (600 and 1000) default to Normal
        if self.bme_rr > 1000:
            bme_rhythm = "Bradycardia"
        elif self.bme_rr < 600:
            bme_rhythm = "Tachycardia"
        else:
            bme_rhythm = "Normal Sinus Rhythm"

        # Step 2: Check QRS duration (120ms or less defaults to Narrow)
        if self.bme_qrs > 120:
            bme_qrs_type = "with Wide QRS"
        else:
            bme_qrs_type = "with Narrow QRS"

        # Step 3: Combine and print everything
        bme_result = bme_rhythm + " " + bme_qrs_type
        print("Measurements -> RR:", self.bme_rr, "ms, QRS:", self.bme_qrs, "ms")
        print("Result:", bme_result)
        print("-" * 40)


# --- Quick Test Cases ---
bme_t1 = ECGReading(550, 90)    # Tachycardia Narrow
bme_t1.classify()

bme_t2 = ECGReading(1100, 140)  # Bradycardia Wide
bme_t2.classify()

bme_t3 = ECGReading(600, 120)   # Normal Narrow (Boundary check)
bme_t3.classify()

bme_t4 = ECGReading(850, 130)   # Normal Wide
bme_t4.classify()
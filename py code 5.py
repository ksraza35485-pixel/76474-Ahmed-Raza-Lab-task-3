class BPTracker:
    def __init__(self, bme_name):
        self.bme_name = bme_name
        self.bme_readings = []

    def loadReadings(self, bme_days):
        for bme_i in range(bme_days):
            bme_val = int(input(f"Enter Day {bme_i + 1} systolic BP: "))
            self.bme_readings.append(bme_val)

    def analyse(self):
        bme_normal = 0
        bme_elevated = 0
        bme_hyper = 0
        bme_max_val = -1
        bme_max_day = 0
        bme_worsening = True
        
        bme_total = len(self.bme_readings)
        
        # Count categories and find max reading
        for bme_i in range(bme_total):
            bme_v = self.bme_readings[bme_i]
            
            if bme_v < 120:
                bme_normal += 1
            elif 120 <= bme_v <= 129:
                bme_elevated += 1
            else:
                bme_hyper += 1
                
            if bme_v > bme_max_val:
                bme_max_val = bme_v
                bme_max_day = bme_i + 1 # Convert 0-index to Day 1

        # Check consecutive pairs for trend
        if bme_total > 1:
            for bme_i in range(bme_total - 1):
                if self.bme_readings[bme_i + 1] <= self.bme_readings[bme_i]:
                    bme_worsening = False
        else:
            bme_worsening = False

        # Print outputs
        print(f"\n--- Analysis for {self.bme_name} ---")
        print(f"Normal: {bme_normal}, Elevated: {bme_elevated}, Hypertensive: {bme_hyper}")
        print(f"Highest Reading: {bme_max_val} on Day {bme_max_day}")
        
        if bme_worsening:
            print("Worsening trend detected")
        else:
            print("No consistent worsening")

# Test execution
if __name__ == "__main__":
    bme_p = BPTracker("Alex")
    bme_p.loadReadings(4)
    bme_p.analyse()
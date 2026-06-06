class RehabTracker:
    def __init__(self, bme_num_joints, bme_num_sessions):
        # Store the dimensions
        self.bme_num_joints = bme_num_joints
        self.bme_num_sessions = bme_num_sessions
        
        # Initialize a 2D list (list of lists) with zeros
        self.bme_readings = []
        for bme_i in range(bme_num_joints):
            bme_row = []
            for bme_j in range(bme_num_sessions):
                bme_row.append(0)
            self.bme_readings.append(bme_row)

    def enterReadings(self):
        print("--- Enter ROM Readings ---")
        # Outer loop goes through each joint (rows)
        for bme_joint_idx in range(self.bme_num_joints):
            print(f"Joint {bme_joint_idx + 1}:")
            
            # Inner loop goes through each session for that joint (columns)
            for bme_session_idx in range(self.bme_num_sessions):
                bme_val = float(input(f"  Session {bme_session_idx + 1} reading (degrees): "))
                self.bme_readings[bme_joint_idx][bme_session_idx] = bme_val
        print() # Extra line for spacing

    def analyseProgress(self):
        print("--- Analysis Report ---")
        # Loop through joints first so we can summarize each joint one by one
        for bme_joint_idx in range(self.bme_num_joints):
            print(f"Analyzing Joint {bme_joint_idx + 1}:")
            
            # Loop through all sessions for this specific joint
            for bme_session_idx in range(self.bme_num_sessions):
                bme_current_reading = self.bme_readings[bme_joint_idx][bme_session_idx]
                
                # Check for low mobility warning immediately
                if bme_current_reading < 30:
                    print(f"  [WARNING] Session {bme_session_idx + 1} has Low Mobility! ({bme_current_reading} degrees)")
            
            # Calculate improvement from session 1 (index 0) to final session (index -1)
            bme_start_rom = self.bme_readings[bme_joint_idx][0]
            bme_final_rom = self.bme_readings[bme_joint_idx][self.bme_num_sessions - 1]
            bme_total_improvement = bme_final_rom - bme_start_rom
            
            # Print the per-joint summary right after finishing its inner loop
            print(f"  Summary for Joint {bme_joint_idx + 1}:")
            print(f"    Starting ROM: {bme_start_rom} degrees")
            print(f"    Final ROM: {bme_final_rom} degrees")
            print(f"    Total Improvement: {bme_total_improvement} degrees")
            print("-" * 30)


# Example execution to show how it runs (you can omit this part if your teacher only wants the class)
if __name__ == "__main__":
    # Let's say we have 2 joints and 3 sessions
    bme_tracker = RehabTracker(2, 3)
    
    # Call the method to input data
    bme_tracker.enterReadings()
    
    # Call the method to process and print results
    bme_tracker.analyseProgress()
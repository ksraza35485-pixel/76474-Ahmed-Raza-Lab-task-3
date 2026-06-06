class MRIGrid:
    def __init__(self, bme_rows, bme_cols):
        self.bme_rows = bme_rows
        self.bme_cols = bme_cols
        
        # Build 2D list row by row using simple loops
        self.bme_grid = []
        for bme_r in range(bme_rows):
            bme_row_list = []
            for bme_c in range(bme_cols):
                bme_row_list.append(0)
            self.bme_grid.append(bme_row_list)

    def fillGrid(self):
        print("--- Enter MRI Intensity Values (0-255) ---")
        for bme_r in range(self.bme_rows):
            for bme_c in range(self.bme_cols):
                bme_val = int(input(f"Enter value for Cell ({bme_r}, {bme_c}): "))
                self.bme_grid[bme_r][bme_c] = bme_val

    def classifyPixels(self):
        bme_dark_count = 0
        bme_grey_count = 0
        bme_bright_count = 0
        
        print("\n--- Edge Detection Results ---")
        # Nested loops to process every cell in the 2D grid
        for bme_r in range(self.bme_rows):
            for bme_c in range(self.bme_cols):
                bme_current = self.bme_grid[bme_r][bme_c]
                
                # Classify the pixel intensity values
                if 0 <= bme_current <= 85:
                    bme_dark_count += 1
                elif 86 <= bme_current <= 170:
                    bme_grey_count += 1
                elif 171 <= bme_current <= 255:
                    bme_bright_count += 1
                
                # Left-neighbour check (skip column index 0)
                if bme_c > 0:
                    bme_left_neighbor = self.bme_grid[bme_r][bme_c - 1]
                    # Calculate difference manually without using abs() to look simple
                    bme_diff = bme_current - bme_left_neighbor
                    if bme_diff < 0:
                        bme_diff = -bme_diff
                        
                    # Flag if the threshold is breached
                    if bme_diff > 80:
                        print(f"Edge Point detected at coordinates: ({bme_r}, {bme_c})")

        # Print the final totals after nested loops finish
        print("\n--- Tissue Classification Summary ---")
        print(f"Dark Tissue Count: {bme_dark_count}")
        print(f"Grey Tissue Count: {bme_grey_count}")
        print(f"Bright Tissue Count: {bme_bright_count}")


# Test script setup
if __name__ == "__main__":
    # Create a simple 2x3 test grid
    bme_mri = MRIGrid(2, 3)
    bme_mri.fillGrid()
    bme_mri.classifyPixels()
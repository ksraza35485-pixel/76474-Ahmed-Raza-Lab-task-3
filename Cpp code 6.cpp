#include <iostream>
using namespace std;

class ImageGrid 
{
    int numRows, numCols;
    int matrix[20][20];

public:
    ImageGrid(int r, int c) 
	{
        numRows = r;
        numCols = c;
    }

    void fillValues() 
	{
        for(int r = 0; r < numRows; r++)
		 {
            for(int c = 0; c < numCols; c++)
			 {
                cout << "Value at row " << r << " col " << c << ": ";
                cin >> matrix[r][c];
            }
        }
    }

    void analyzeGrid()
	 {
        int dCount = 0, gCount = 0, bCount = 0;

        for(int i = 0; i < numRows; i++)
		 {
            for(int j = 0; j < numCols; j++)
			 {
                
                int val = matrix[i][j];
                if(val <= 85) dCount++;
                else if(val <= 170) gCount++;
                else bCount++;

                // checking edges
                if(j > 0) {
                    int diff = matrix[i][j] - matrix[i][j-1];
                    if(diff < 0) diff = -diff; // making it positive

                    if(diff > 80) {
                        cout << "Edge Point -> (" << i << "," << j << ")" << endl;
                    }
                }
            }
        }

        cout << "\n[Results]" << endl;
        cout << "Dark: " << dCount << "\nGey: " << gCount << "\nBright: " << bCount << endl;
    }
};

int main() 
{
    ImageGrid obj(3, 3);
    obj.fillValues();
    
    cout << "\nProcessing...";
    obj.analyzeGrid();
    
    return 0;
}

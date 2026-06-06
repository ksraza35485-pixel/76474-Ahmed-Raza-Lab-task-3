#include <iostream>
using namespace std;

class MobilityTracker
 {
    int joints;
    int sessions;
    float rom[10][10];

public:
    MobilityTracker(int j, int s)
	 {
        joints = j;
        sessions = s;
    }

    void getReadings()
	 {
        for(int r = 0; r < joints; r++)
		 {
            for(int c = 0; c < sessions; c++)
			 {
                cout << "Joint " << r+1 << " - Session " << c+1 << " ROM: ";
                cin >> rom[r][c];
            }
        }
    }

    void showReport() 
	{
        for(int r = 0; r < joints; r++)
		 {
            cout << "\n--- Joint " << r+1 << " ---" << endl;

            for(int c = 0; c < sessions; c++) 
			{
                if(rom[r][c] < 30) 
				{
                    cout << "Alert: Low mobility found in session " << c+1 << endl;
                }
            }

            float diff = rom[r][sessions-1] - rom[r][0];
            cout << "Improvement calculated: " << diff << " deg" << endl;
        }
    }
};

int main() 
{
    MobilityTracker patient(3, 4);
    
    patient.getReadings();
    cout << "\n--- Final Report ---\n";
    patient.showReport();

    return 0;
}

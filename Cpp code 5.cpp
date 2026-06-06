#include <iostream>
#include <string>
using namespace std;

class BpLog 
{
    string pName;
    int bp[30];
    int days;

public:
    BpLog(string name) 
	{
        pName = name;
    }

    void load(int d) 
	{
        days = d;
        for (int i = 0; i < days; i++) 
		{
            cout << "Day " << i + 1 << " Systolic BP: ";
            cin >> bp[i];
        }
    }

    void check()
	 {
        int normal = 0, elevated = 0, high = 0;
        int max_bp = bp[0];
        int max_day = 1;
        bool worsening = true;

        for (int i = 0; i < days; i++) 
		{
            if (bp[i] < 120) normal++;
            else if (bp[i] <= 129) elevated++;
            else high++;

            if (bp[i] > max_bp)
			 {
                max_bp = bp[i];
                max_day = i + 1;
            }
        }

        // checking trend
        for (int i = 0; i < days - 1; i++)
		 {
            if (bp[i+1] <= bp[i])
			 {
                worsening = false;
                break;
            }
        }

        cout << "\n-------------------------\n";
        cout << "Patient: " << pName << endl;
        cout << "Normal: " << normal << "\nElevated: " << elevated << "\nHigh: " << high << endl;
        cout << "Max BP: " << max_bp << " (Day " << max_day << ")" << endl;

        if (worsening) 
            cout << "Trend: Worsening" << endl;
        else 
            cout << "Trend: Stable/No continuous rise" << endl;
    }
};

int main()
 {
    BpLog patient("Ali");
    patient.load(5);
    patient.check();
    return 0;
}

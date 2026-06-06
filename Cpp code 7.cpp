#include <iostream>
#include <string>
using namespace std;

class WardManager
 {
    string name;
    int total_beds;
    string bed_status[20];

public:
    WardManager(string n, int count) 
	{
        name = n;
        total_beds = count;
        for(int i = 0; i < total_beds; i++) 
		{
            bed_status[i] = "Free";
        }
    }

    void addPatient(string pName)
	 {
        int space_found = 0;

        for(int i = 0; i < total_beds; i++)
		 {
            if(bed_status[i] == "Free")
			 {
                bed_status[i] = "Occupied";
                cout << pName << " got Bed " << i+1 << " in " << name << endl;
                space_found = 1;
                break;
            }
        }

        if(space_found == 0)
		 {
            cout << "No space available in " << name << " ward!" << endl;
        }
    }

    void removePatient(int bNo)
	 {
        if(bNo >= 1 && bNo <= total_beds) 
		{
            if(bed_status[bNo - 1] == "Occupied") 
			{
                bed_status[bNo - 1] = "Free";
                cout << "Patient discharged from Bed " << bNo << endl;
            }
			 else 
			 {
                cout << "Bed " << bNo << " is already free." << endl;
            }
        } 
		else 
		{
            cout << "Wrong bed number!" << endl;
        }
    }
};

int main() 
{
    WardManager w1("Cardiology", 2);
    
    w1.addPatient("Haiqa");
    w1.addPatient("Sibgha");
    w1.addPatient("Musa");

    w1.removePatient(1);
    w1.removePatient(1);
    w1.removePatient(5);

    return 0;
}

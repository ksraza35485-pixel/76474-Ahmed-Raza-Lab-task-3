#include <iostream>
#include <string>
using namespace std;

class Medicine 
{
    float wt;
    int age;
    string drug;

public:
    Medicine(float w, int a, string d) 
	{
        wt = w;
        this->age = a;
        drug = d;
    }

    float calculate()
	 {
        float dose = wt * 5.0;

        if (age < 12)
		 {
            dose *= 0.7;
        } 
        else if (age > 65) 
		{
            dose *= 0.8;
        }

        if (dose > 500)
		 {
            cout << "Warning: Maximum limit reached (500mg applied)!" << endl;
            dose = 500;
        }
        return dose;
    }

    void print() 
	{
        cout << "\n--- Prescription Details ---" << endl;
        cout << "Drug Name: " << drug << endl;
        cout << "Weight: " << wt << " kg" << endl;
        cout << "Age: " << age << endl;
        cout << "Final Dose: " << calculate() << " mg" << endl;
    }
};

int main() 
{
    Medicine m1(70, 30, "Paracetamol");
    Medicine m2(40, 10, "Amoxicillin");
    Medicine m3(80, 70, "Ibuprofen");
    Medicine m4(150, 8, "Azithromycin");

    m1.print();
    m2.print();
    m3.print();
    m4.print();

    return 0;
}

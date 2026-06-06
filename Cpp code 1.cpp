#include <iostream>
#include <string>
using namespace std;

class Patient {
public:
    string p_name;
    int p_age;
    int heart_rate;
    float spo2;

    // constructor
    Patient(string name, int age, int hr, float sp) {
        p_name = name;
        p_age = age;
        heart_rate = hr;
        spo2 = sp;
    }

    void showData() {
        cout << "\n-----------------------" << endl;
        cout << "Patient Name: " << p_name << endl;
        cout << "Age: " << p_age << endl;
        cout << "Heart Rate: " << heart_rate << " bpm" << endl;
        cout << "SpO2 Level: " << spo2 << "%" << endl;
    }

    void finalStatus() {
        bool isCritical = false;

        // validation checks
        if (heart_rate < 60) {
            cout << "Warning: Low pulse rate." << endl;
            isCritical = true;
        }
        else if (heart_rate > 100) {
            cout << "Warning: High pulse rate." << endl;
            isCritical = true;
        }

        if (spo2 < 95) {
            cout << "Warning: Oxygen is low." << endl;
            isCritical = true;
        }

        // printing final report
        if (isCritical == true) {
            cout << "Final Status: CRITICAL" << endl;
        } else {
            cout << "Final Status: STABLE" << endl;
        }
    }
};

int main() {
    // hardcoded test cases
    Patient pt1("Ali", 25, 75, 98);
    Patient pt2("Sara", 40, 110, 97);
    Patient pt3("Ahmed", 20, 96, 99);

    pt1.showData();
    pt1.finalStatus();

    pt2.showData();
    pt2.finalStatus();

    pt3.showData();
    pt3.finalStatus();

    return 0;
}

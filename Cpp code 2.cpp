#include <iostream>
using namespace std;

class ECG_Reading {
    int rrInterval;
    int qrsDuration;

public:
    // parameterized constructor
    ECG_Reading(int r, int q) {
        rrInterval = r;
        qrsDuration = q;
    }

    void checkRhythm() {
        // checks for bradycardia
        if (rrInterval > 1000) {
            if (qrsDuration > 120) {
                cout << "Bradycardia with Wide QRS\n";
            } else {
                cout << "Bradycardia with Narrow QRS\n";
            }
        }
        // checks for tachycardia
        else if (rrInterval < 600) {
            if (qrsDuration > 120) {
                cout << "Tachycardia with Wide QRS\n";
            } else {
                cout << "Tachycardia with Narrow QRS\n";
            }
        }
        // normal case
        else {
            if (qrsDuration > 120) {
                cout << "Normal Rhythm with Wide QRS\n";
            } else {
                cout << "Normal Rhythm with Narrow QRS\n";
            }
        }
    }
};

int main() {
    ECG_Reading case1(1200, 130);
    ECG_Reading case2(1100, 100);
    ECG_Reading case3(500, 140);
    ECG_Reading case4(800, 100);

    case1.checkRhythm();
    case2.checkRhythm();
    case3.checkRhythm();
    case4.checkRhythm();

    return 0;
}

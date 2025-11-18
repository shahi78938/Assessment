#include <iostream>
using namespace std;

// Using Bubble Sort for sorting the elements
void sort(double numbers[], int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (numbers[j] > numbers[j + 1]) {
                double temp = numbers[j];
                numbers[j] = numbers[j + 1];
                numbers[j + 1] = temp;
            }
        }

    }
}

// Function to sort and return median
double sortAndFindMedian(double numbers[], int n) {
    sort(numbers, n);
    if (n % 2 == 0) {
        return (numbers[n/2 - 1] + numbers[n/2]) / 2.0;
    }
    return numbers[n/2];
}

int main() {
    int n;
    cout << "Enter the number of elements: ";
    cin >> n;
    if (n <= 0 || n > 100) {
        cout << "Invalid size, Enter between 1 and 100" << endl;
        return 0;
    }
    double numbers[100];
    cout << "Enter " << n << " numbers:" << endl;
    for (int i = 0; i < n; i++) {
        cin >> numbers[i];
    }
    double median = sortAndFindMedian(numbers, n);
    cout << "\nSorted numbers: ";
    for (int i = 0; i < n; i++) {
        cout << numbers[i] << " ";
    }
    cout << endl;
    cout << "Median: " << median << endl;
    return 0;
}

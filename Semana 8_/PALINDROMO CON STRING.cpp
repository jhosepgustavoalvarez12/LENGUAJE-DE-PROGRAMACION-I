#include <iostream>
#include <string>
#include <algorithm>  // count, reverse, transform, sort
#include <cctype>     // toupper
using namespace std;

int main() {
    string s = "banana";

    // 1. Contar las 'a' (no cambia el texto)
    cout << count(s.begin(), s.end(), 'a') << endl;   // 3

    // 2. Invertir
    reverse(s.begin(), s.end());
    cout << s << endl;                                // ananab

    // 3. Pasar a mayusculas
    transform(s.begin(), s.end(), s.begin(), ::toupper);
    cout << s << endl;                                // ANANAB

    // 4. Ordenar
    sort(s.begin(), s.end());
    cout << s << endl;                                // AAABNN
	
	string a = "anitalavalatina"; 
	
	cout << count(a.begin(), a.end(), 'a') << endl;   // 3

    // 2. Invertir
    reverse(a.begin(), a.end());
    cout << a << endl;                                // ananab

    // 3. Pasar a mayusculas
    transform(a.begin(), a.end(), a.begin(), ::toupper);
    cout << a << endl;                                // ANANAB

    // 4. Ordenar
    sort(a.begin(), a.end());
    cout << a << endl;  
    return 0;
}
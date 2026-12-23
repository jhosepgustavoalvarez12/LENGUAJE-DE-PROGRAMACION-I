#include <iostream>
#include <string>
#include <algorithm>  // reverse, transform, count, sort
#include <cctype>     // isalpha, isdigit, toupper, etc.
using namespace std;

int main() {
    string s;
    cout << "Escribe un texto: ";
    getline(cin, s);   // lee tambien los espacios

    // ----- PARTE 1: <algorithm> -----
    // Usamos copias para no dañar el texto original

    string invertido = s;
    reverse(invertido.begin(), invertido.end());
    cout << "Invertido:  " << invertido << endl;

    string mayus = s;
    transform(mayus.begin(), mayus.end(), mayus.begin(), ::toupper);
    cout << "Mayusculas: " << mayus << endl;

    string minus = s;
    transform(minus.begin(), minus.end(), minus.begin(), ::tolower);
    cout << "Minusculas: " << minus << endl;

    string ordenado = s;
    sort(ordenado.begin(), ordenado.end());
    cout << "Ordenado:   " << ordenado << endl;

    cout << "Letras 'a': " << count(s.begin(), s.end(), 'a') << endl;

    // ----- PARTE 2: <cctype> (revisa caracter por caracter) -----
    int letras = 0, digitos = 0, espacios = 0;
    int alfanum = 0, mayusculas = 0, minusculas = 0;

    for (unsigned char c : s) {
        if (isalpha(c)) letras++;
        if (isdigit(c)) digitos++;
        if (isspace(c)) espacios++;
        if (isalnum(c)) alfanum++;
        if (isupper(c)) mayusculas++;
        if (islower(c)) minusculas++;
    }

    cout << "\nLetras:          " << letras << endl;
    cout << "Digitos:         " << digitos << endl;
    cout << "Espacios:        " << espacios << endl;
    cout << "Letras o digitos: " << alfanum << endl;
    cout << "Mayusculas:      " << mayusculas << endl;
    cout << "Minusculas:      " << minusculas << endl;

    return 0;
}
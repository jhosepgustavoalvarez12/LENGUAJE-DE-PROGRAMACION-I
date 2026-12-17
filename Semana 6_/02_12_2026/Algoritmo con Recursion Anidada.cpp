#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

int paso = 0;   // contador de pasos de la prueba de escritorio

void fila(string llamada, string menor, string div, string mod,
          string accion, string resultado) {
    paso++;
    cout << "| " << setw(4)  << left << paso
         << "| " << setw(18) << left << llamada
         << "| " << setw(8)  << left << menor
         << "| " << setw(7)  << left << div
         << "| " << setw(7)  << left << mod
         << "| " << setw(52) << left << accion
         << "| " << setw(10) << left << resultado << "|" << endl;
}

void linea() {
    cout << "+-----+-------------------+---------+--------+--------+"
         << "-----------------------------------------------------+-----------+" << endl;
}

// Recursion anidada: una llamada recursiva dentro del argumento de otra
int suma(int n) {
    string nombre = "suma(" + to_string(n) + ")";

    if (n < 10) {                                   // caso base
        fila(nombre, "Si", "-", "-", "Caso base", to_string(n));
        return n;
    }

    fila(nombre, "No", to_string(n / 10), to_string(n % 10),
         "Necesita suma(" + to_string(n / 10) + ") para armar su argumento",
         "Esperar");

    int interno = suma(n / 10);                     // llamada interna
    int arg = n % 10 + interno;

    fila(nombre + " continua", "-", "-", "-",
         "suma(" + to_string(n / 10) + ")=" + to_string(interno) +
         ", calcula suma(" + to_string(n % 10) + "+" + to_string(interno) +
         ")=suma(" + to_string(arg) + ")",
         "Esperar");

    return suma(arg);                               // llamada externa
}

int main() {
    int n;
    cout << "Ingrese un numero: ";
    cin >> n;

    cout << "\nPRUEBA DE ESCRITORIO" << endl;
    linea();
    cout << "| Paso| Llamada           | n < 10  | n / 10 | n % 10 | "
         << "Que hace                                            | Resultado |" << endl;
    linea();

    int r = suma(n);

    linea();
    cout << "\nResultado final: suma(" << n << ") = " << r << endl;
    return 0;
}
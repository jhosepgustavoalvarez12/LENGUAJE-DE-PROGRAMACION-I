#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;

// ---------- PROTOTIPOS ----------
void leerDatos(vector<int>& v, int n);
void mostrar(const vector<int>& v);
void ordenarAscendente(vector<int>& v);
void ordenarDescendente(vector<int>& v);

// ---------- PROGRAMA PRINCIPAL ----------
int main() {
    vector<int> datos;
    int n;

    cout << "Cuantos numeros desea ordenar? ";
    cin >> n;

    while (n <= 0) {
        cout << "Ingrese un valor mayor que 0: ";
        cin >> n;
    }

    leerDatos(datos, n);

    cout << "\nArreglo inicial: ";
    mostrar(datos);

    ordenarAscendente(datos);
    cout << "\nOrdenado de menor a mayor: ";
    mostrar(datos);

    ordenarDescendente(datos);
    cout << "\nOrdenado de mayor a menor: ";
    mostrar(datos);

    system("pause");
    return 0;
}

// ---------- DEFINICIONES ----------
void leerDatos(vector<int>& v, int n) {
    int x;
    for (int i = 0; i < n; i++) {
        cout << "Numero " << i + 1 << ": ";
        cin >> x;
        v.push_back(x);
    }
}

void mostrar(const vector<int>& v) {
    for (int i = 0; i < (int)v.size(); i++)
        cout << v[i] << " ";
    cout << endl;
}

// Busca el MENOR de la parte no ordenada
void ordenarAscendente(vector<int>& v) {
    int n = v.size();

    for (int i = 0; i < n - 1; i++) {
        int minimo = i;

        for (int j = i + 1; j < n; j++) {
            if (v[j] < v[minimo])            // menor que
                minimo = j;
        }

        if (minimo != i) {
            int aux = v[i];
            v[i] = v[minimo];
            v[minimo] = aux;
        }
    }
}

// Busca el MAYOR de la parte no ordenada
void ordenarDescendente(vector<int>& v) {
    int n = v.size();

    for (int i = 0; i < n - 1; i++) {
        int maximo = i;

        for (int j = i + 1; j < n; j++) {
            if (v[j] > v[maximo])            // mayor que
                maximo = j;
        }

        if (maximo != i) {
            int aux = v[i];
            v[i] = v[maximo];
            v[maximo] = aux;
        }
    }
}
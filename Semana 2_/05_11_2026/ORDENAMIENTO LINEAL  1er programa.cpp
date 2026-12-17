#include <iostream>
using namespace std;

void mostrar(int a[], int n) {
    for (int i = 0; i < n; i++)
        cout << a[i] << " ";
    cout << endl;
}

int main() {
    int a[] = {8, 3, 6, 2};
    int n = 4;

    cout << "Arreglo inicial: ";
    mostrar(a, n);
    cout << endl;

    for (int i = 0; i < n - 1; i++) {
        int minimo = i;                      // posicion del menor

        for (int j = i + 1; j < n; j++) {
            if (a[j] < a[minimo])
                minimo = j;
        }

        if (minimo != i) {                   // intercambio
            int aux = a[i];
            a[i] = a[minimo];
            a[minimo] = aux;
        }

        cout << "Pasada " << i + 1 << ": ";
        mostrar(a, n);
    }

    cout << "\nArreglo ordenado: ";
    mostrar(a, n);

    system("pause");
    return 0;
}
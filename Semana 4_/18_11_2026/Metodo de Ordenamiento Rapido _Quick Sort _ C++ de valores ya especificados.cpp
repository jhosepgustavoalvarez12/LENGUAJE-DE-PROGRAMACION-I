#include <iostream>
using namespace std;

// FUNCIONES PROTOTIPO
void mostrar(int a[], int n);
void quickSort(int a[], int inicio, int fin, int n);

// FUNCION PRINCIPAL
int main()
{
    int a[5] = {64, 25, 12, 22, 11};
    int n = 5;

    cout << "METODO DE ORDENAMIENTO QUICK SORT" << endl;

    cout << "\nArreglo original: ";
    mostrar(a, n);

    quickSort(a, 0, n - 1, n);

    cout << "\nArreglo ordenado: ";
    mostrar(a, n);

    return 0;
}

// FUNCION PARA MOSTRAR EL ARREGLO
void mostrar(int a[], int n)
{
    for (int i = 0; i < n; i++)
    {
        cout << a[i] << " ";
    }
    cout << endl;
}

// FUNCION DE ORDENAMIENTO QUICK SORT
void quickSort(int a[], int inicio, int fin, int n)
{
    int i = inicio, j = fin;
    int pivote = a[(inicio + fin) / 2];
    int aux;

    cout << "\nPivote seleccionado: " << pivote << endl;

    do
    {
        while (a[i] < pivote)
            i++;

        while (a[j] > pivote)
            j--;

        if (i <= j)
        {
            aux = a[i];
            a[i] = a[j];
            a[j] = aux;

            cout << "Intercambio: ";
            mostrar(a, n);

            i++;
            j--;
        }

    } while (i <= j);

    if (inicio < j)
        quickSort(a, inicio, j, n);

    if (i < fin)
        quickSort(a, i, fin, n);
}
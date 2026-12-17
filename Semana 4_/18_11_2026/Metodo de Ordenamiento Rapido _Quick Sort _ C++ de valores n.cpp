#include <iostream>
using namespace std;

// FUNCIONES PROTOTIPO
void ingresar(int a[], int n);
void mostrar(int a[], int n);
int particion(int a[], int inicio, int fin, int n);
void quickSort(int a[], int inicio, int fin, int n);

// FUNCION PRINCIPAL
int main()
{
    int a[100], n;

    cout << "METODO DE ORDENAMIENTO QUICK SORT" << endl;

    cout << "\nCuantos numeros desea ingresar: ";
    cin >> n;

    if (n < 1 || n > 100)
    {
        cout << "Cantidad no valida.";
        return 0;
    }

    ingresar(a, n);

    cout << "\nARREGLO ORIGINAL: ";
    mostrar(a, n);

    quickSort(a, 0, n - 1, n);

    cout << "\nARREGLO ORDENADO: ";
    mostrar(a, n);

    return 0;
}

// FUNCION PARA INGRESAR LOS DATOS
void ingresar(int a[], int n)
{
    for (int i = 0; i < n; i++)
    {
        cout << "Ingrese el numero [" << i << "]: ";
        cin >> a[i];
    }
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

// FUNCION PARA REALIZAR LA PARTICION
int particion(int a[], int inicio, int fin, int n)
{
    int pivote = a[fin];
    int i = inicio - 1;
    int aux;

    cout << "\n================================";
    cout << "\nPARTICION";
    cout << "\nTramo [" << inicio << "," << fin << "]";
    cout << "\nPivote = " << pivote;
    cout << "\ni = " << i << endl;

    for (int j = inicio; j < fin; j++)
    {
        cout << "\nj = " << j << ": ";
        cout << a[j] << " <= " << pivote << "? ";

        if (a[j] <= pivote)
        {
            cout << "SI";

            i++;

            cout << " -> i = " << i;

            if (i != j)
            {
                aux = a[i];
                a[i] = a[j];
                a[j] = aux;

                cout << " INTERCAMBIO";
            }
            else
            {
                cout << " SIN INTERCAMBIO";
            }
        }
        else
        {
            cout << "NO";
            cout << " -> i = " << i;
        }

        cout << "\nArreglo: ";
        mostrar(a, n);
    }

    // COLOCAR EL PIVOTE EN SU POSICION
    aux = a[i + 1];
    a[i + 1] = a[fin];
    a[fin] = aux;

    cout << "\nP = i + 1 = " << i + 1;

    cout << "\nResultado de la particion: ";
    mostrar(a, n);

    return i + 1;
}

// FUNCION DE ORDENAMIENTO QUICK SORT
void quickSort(int a[], int inicio, int fin, int n)
{
    if (inicio < fin)
    {
        int p = particion(a, inicio, fin, n);

        quickSort(a, inicio, p - 1, n);

        quickSort(a, p + 1, fin, n);
    }
}
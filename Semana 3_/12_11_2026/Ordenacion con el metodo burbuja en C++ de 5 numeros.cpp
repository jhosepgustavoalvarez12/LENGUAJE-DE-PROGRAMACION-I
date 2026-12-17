#include <iostream>

using namespace std;

// Funciones prototipo
void ingresar(int numeros[]);
void burbuja(int numeros[]);
void mostrar(int numeros[]);

int main()
{
    int numeros[5];

    cout << "METODO DE ORDENAMIENTO BURBUJA" << endl;
    cout << endl;

    ingresar(numeros);

    burbuja(numeros);

    cout << endl;
    cout << "Numeros ordenados:" << endl;

    mostrar(numeros);

    return 0;
}

// Funcion para ingresar los numeros
void ingresar(int numeros[])
{
    int i;

    for(i = 0; i < 5; i++)
    {
        cout << "Ingrese el numero " << i << ": ";
        cin >> numeros[i];
    }
}

// Funcion de ordenamiento burbuja
void burbuja(int numeros[])
{
    int i, j, aux;

    for(i = 0; i < 4; i++)
    {
        cout << endl;
        cout << "PASADA " << i + 1 << endl;

        for(j = 0; j < 4 - i; j++)
        {
            if(numeros[j] > numeros[j + 1])
            {
                aux = numeros[j];
                numeros[j] = numeros[j + 1];
                numeros[j + 1] = aux;

                cout << "j = " << j << ": Intercambio ";
            }
            else
            {
                cout << "j = " << j << ": No intercambio ";
            }

            mostrar(numeros);
        }
    }
}

// Funcion para mostrar los numeros
void mostrar(int numeros[])
{
    int i;

    cout << "[ ";

    for(i = 0; i < 5; i++)
    {
        cout << numeros[i] << " ";
    }

    cout << "]" << endl;
}
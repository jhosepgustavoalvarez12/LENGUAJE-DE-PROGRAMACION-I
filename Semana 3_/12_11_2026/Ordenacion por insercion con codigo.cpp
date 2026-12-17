#include <iostream>

using namespace std;

// Funciones prototipo
void ordenarInsercion(int numeros[]);
void mostrar(int numeros[]);

int main()
{
    int numeros[5] = {64, 25, 12, 22, 11};

    cout << "METODO DE ORDENAMIENTO POR INSERCION" << endl;
    cout << endl;

    cout << "Numeros iniciales:" << endl;
    mostrar(numeros);

    ordenarInsercion(numeros);

    cout << endl;
    cout << "RESULTADO FINAL:" << endl;

    mostrar(numeros);

    return 0;
}

// Funcion para ordenar mediante insercion
void ordenarInsercion(int numeros[])
{
    int i, j, aux;

    for(i = 1; i < 5; i++)
    {
        aux = numeros[i];
        j = i - 1;

        cout << endl;
        cout << "PASADA " << i << endl;

        while(j >= 0 && numeros[j] > aux)
        {
            numeros[j + 1] = numeros[j];
            j--;
        }

        numeros[j + 1] = aux;

        mostrar(numeros);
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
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

    cout << "DATOS INICIALES:" << endl;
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
        cout << "================================" << endl;
        cout << "PASADA " << i << endl;
        cout << "================================" << endl;

        cout << "aux = " << aux << endl;

        while(j >= 0 && numeros[j] > aux)
        {
            cout << "j = " << j << endl;

            cout << numeros[j] << " > " << aux;
            cout << " : SI, desplaza" << endl;

            numeros[j + 1] = numeros[j];

            mostrar(numeros);

            j--;
        }

        if(j >= 0)
        {
            cout << "j = " << j << endl;
            cout << numeros[j] << " > " << aux;
            cout << " : NO, termina desplazamiento" << endl;
        }

        numeros[j + 1] = aux;

        cout << "Insertar " << aux << " en la posicion "
             << j + 1 << endl;

        cout << "Resultado de la pasada " << i << ":" << endl;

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
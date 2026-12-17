#include <iostream>

using namespace std;

void ordenarShell(int numeros[]);
void mostrar(int numeros[]);

int main()
{
    int numeros[5] = {64, 25, 12, 22, 11};

    cout << "METODO DE ORDENACION POR INSERCION CON INCREMENTO (SHELL)" << endl;
    cout << endl;

    cout << "DATOS INICIALES:" << endl;
    mostrar(numeros);

    cout << endl;

    ordenarShell(numeros);

    cout << endl;
    cout << "RESULTADO FINAL:" << endl;
    mostrar(numeros);

    return 0;
}

void ordenarShell(int numeros[])
{
    int i, j, aux, gap;

    for (gap = 5 / 2; gap > 0; gap = gap / 2)
    {
        cout << endl;
        cout << "==================================" << endl;
        cout << "INCREMENTO GAP = " << gap << endl;
        cout << "==================================" << endl;

        for (i = gap; i < 5; i++)
        {
            aux = numeros[i];
            j = i;

            cout << endl;
            cout << "i = " << i << endl;
            cout << "aux = " << aux << endl;

            while (j >= gap)
            {
                cout << "j = " << j << endl;

                cout << "Comparar: " << numeros[j - gap]
                     << " > " << aux << endl;

                if (numeros[j - gap] > aux)
                {
                    cout << "SI, se desplaza " << numeros[j - gap] << endl;

                    numeros[j] = numeros[j - gap];

                    cout << "Arreglo despues del desplazamiento:" << endl;
                    mostrar(numeros);

                    j = j - gap;
                }
                else
                {
                    cout << "NO, termina el desplazamiento." << endl;
                    break;
                }
            }

            numeros[j] = aux;

            cout << "Insertar " << aux << " en la posicion " << j << endl;

            cout << "Arreglo despues de insertar:" << endl;
            mostrar(numeros);
        }
    }
}

void mostrar(int numeros[])
{
    for (int i = 0; i < 5; i++)
    {
        cout << numeros[i] << " ";
    }

    cout << endl;
}
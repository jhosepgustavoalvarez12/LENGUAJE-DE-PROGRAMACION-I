#include <iostream>
#include <iomanip>

using namespace std;

// Prototipos de funciones
void burbuja(int notas[], int n, int &comparaciones, int &intercambios, int &pasadas);
void mostrarResultados(int notas[], int n, int comparaciones, int intercambios, int pasadas);
void copiarArreglo(int origen[], int destino[], int n);

int main()
{
    const int n = 8;

    // Escenario 1: Notas originales
    int notas1[n] = {12, 17, 9, 15, 20, 11, 14, 8};

    // Escenario 2: Mejor caso (ya ordenadas)
    int notas2[n] = {20, 17, 15, 14, 12, 11, 9, 8};

    // Escenario 3: Peor caso (orden inverso)
    int notas3[n] = {8, 9, 11, 12, 14, 15, 17, 20};

    int comparaciones, intercambios, pasadas;

    cout << "==========================================" << endl;
    cout << "       RANKING DEL PRIMER EXAMEN" << endl;
    cout << "          METODO BURBUJA" << endl;
    cout << "==========================================" << endl;

    // PRIMER ESCENARIO
    cout << "\nESCENARIO 1: NOTAS ORIGINALES" << endl;

    comparaciones = 0;
    intercambios = 0;
    pasadas = 0;

    burbuja(notas1, n, comparaciones, intercambios, pasadas);

    mostrarResultados(notas1, n, comparaciones, intercambios, pasadas);

    // SEGUNDO ESCENARIO
    cout << "\n\nESCENARIO 2: MEJOR CASO" << endl;
    cout << "Notas que ya estan ordenadas." << endl;

    comparaciones = 0;
    intercambios = 0;
    pasadas = 0;

    burbuja(notas2, n, comparaciones, intercambios, pasadas);

    mostrarResultados(notas2, n, comparaciones, intercambios, pasadas);

    // TERCER ESCENARIO
    cout << "\n\nESCENARIO 3: PEOR CASO" << endl;
    cout << "Notas en orden inverso." << endl;

    comparaciones = 0;
    intercambios = 0;
    pasadas = 0;

    burbuja(notas3, n, comparaciones, intercambios, pasadas);

    mostrarResultados(notas3, n, comparaciones, intercambios, pasadas);

    cout << "\n==========================================" << endl;
    cout << "          FIN DEL PROGRAMA" << endl;
    cout << "==========================================" << endl;

    return 0;
}

// Funcion para ordenar de mayor a menor
void burbuja(int notas[], int n, int &comparaciones, int &intercambios, int &pasadas)
{
    int i, j, aux;
    int bandera;

    i = 0;
    bandera = 1;

    while (i < n - 1 && bandera == 1)
    {
        bandera = 0;
        pasadas++;

        for (j = 0; j < n - 1 - i; j++)
        {
            comparaciones++;

            if (notas[j] < notas[j + 1])
            {
                aux = notas[j];
                notas[j] = notas[j + 1];
                notas[j + 1] = aux;

                intercambios++;
                bandera = 1;
            }
        }

        i++;
    }
}

// Funcion para mostrar los resultados
void mostrarResultados(int notas[], int n, int comparaciones, int intercambios, int pasadas)
{
    int i;
    int aprobados = 0;
    float suma = 0, promedio;

    cout << "\n------------------------------------------" << endl;
    cout << "RANKING DE MAYOR A MENOR" << endl;
    cout << "------------------------------------------" << endl;

    for (i = 0; i < n; i++)
    {
        cout << i + 1 << ". Puesto: " << notas[i] << endl;

        suma = suma + notas[i];

        if (notas[i] >= 11)
        {
            aprobados++;
        }
    }

    promedio = suma / n;

    cout << "\n------------------------------------------" << endl;
    cout << "RESULTADOS ESTADISTICOS" << endl;
    cout << "------------------------------------------" << endl;

    cout << fixed << setprecision(2);

    cout << "Promedio del salon: " << promedio << endl;
    cout << "Alumnos aprobados: " << aprobados << endl;
    cout << "Alumnos desaprobados: " << n - aprobados << endl;

    cout << "\n------------------------------------------" << endl;
    cout << "COSTO DEL ALGORITMO" << endl;
    cout << "------------------------------------------" << endl;

    cout << "Comparaciones: " << comparaciones << endl;
    cout << "Intercambios: " << intercambios << endl;
    cout << "Pasadas realizadas: " << pasadas << endl;
}

// Funcion para copiar arreglos
void copiarArreglo(int origen[], int destino[], int n)
{
    int i;

    for (i = 0; i < n; i++)
    {
        destino[i] = origen[i];
    }
}
#include <iostream>
#include <iomanip>

using namespace std;

// PROTOTIPOS DE FUNCIONES
void seleccion(int gastos[], int n, int &comparaciones, int &intercambios);
void insercion(int gastos[], int n, int &comparaciones, int &movimientos);
void copiarArreglo(int origen[], int destino[], int n);
void mostrarArreglo(int gastos[], int n);
void buscarMayor(int gastos[], int n, string dias[], int &comparaciones);

int main()
{
    const int n = 7;

    string dias[n] = {
        "Lunes", "Martes", "Miercoles", "Jueves",
        "Viernes", "Sabado", "Domingo"
    };

    // GASTOS ORIGINALES
    int original[n] = {12, 5, 20, 8, 15, 3, 10};

    // ARREGLOS PARA LOS METODOS
    int gastosSeleccion[n];
    int gastosInsercion[n];

    // CONTADORES
    int compS = 0, interS = 0;
    int compI = 0, movI = 0;

    float suma = 0, promedio;
    int encima = 0;
    int comparacionesBusqueda = 0;

    cout << "============================================" << endl;
    cout << "       EN QUE SE ME VA LA PLATA?" << endl;
    cout << "         CONTROL DE GASTOS" << endl;
    cout << "============================================" << endl;

    // MOSTRAR GASTOS ORIGINALES
    cout << "\nGASTOS DE LA SEMANA" << endl;
    cout << "--------------------------------------------" << endl;

    for (int i = 0; i < n; i++)
    {
        cout << dias[i] << ": S/ " << original[i] << endl;
        suma = suma + original[i];
    }

    // TOTAL Y PROMEDIO
    promedio = suma / n;

    for (int i = 0; i < n; i++)
    {
        if (original[i] > promedio)
        {
            encima++;
        }
    }

    cout << "\n--------------------------------------------" << endl;
    cout << "       RESUMEN DE GASTOS" << endl;
    cout << "--------------------------------------------" << endl;

    cout << fixed << setprecision(2);

    cout << "Gasto total: S/ " << suma << endl;
    cout << "Promedio diario: S/ " << promedio << endl;
    cout << "Dias por encima del promedio: " << encima << endl;

    // BUSQUEDA SECUENCIAL
    cout << "\n--------------------------------------------" << endl;
    cout << "       BUSQUEDA SECUENCIAL" << endl;
    cout << "--------------------------------------------" << endl;

    buscarMayor(original, n, dias, comparacionesBusqueda);

    // COPIAR ARREGLOS
    copiarArreglo(original, gastosSeleccion, n);
    copiarArreglo(original, gastosInsercion, n);

    // ORDENAMIENTO POR SELECCION
    seleccion(gastosSeleccion, n, compS, interS);

    cout << "\n============================================" << endl;
    cout << "      ORDENAMIENTO POR SELECCION" << endl;
    cout << "          MAYOR A MENOR" << endl;
    cout << "============================================" << endl;

    mostrarArreglo(gastosSeleccion, n);

    cout << "\nComparaciones: " << compS << endl;
    cout << "Intercambios: " << interS << endl;

    // ORDENAMIENTO POR INSERCION
    insercion(gastosInsercion, n, compI, movI);

    cout << "\n============================================" << endl;
    cout << "      ORDENAMIENTO POR INSERCION" << endl;
    cout << "          MAYOR A MENOR" << endl;
    cout << "============================================" << endl;

    mostrarArreglo(gastosInsercion, n);

    cout << "\nComparaciones: " << compI << endl;
    cout << "Movimientos: " << movI << endl;

    // COMPARACION DE METODOS
    cout << "\n============================================" << endl;
    cout << "       COMPARACION DE METODOS" << endl;
    cout << "============================================" << endl;

    cout << "\nMETODO SELECCION:" << endl;
    cout << "Comparaciones: " << compS << endl;
    cout << "Intercambios: " << interS << endl;

    cout << "\nMETODO INSERCION:" << endl;
    cout << "Comparaciones: " << compI << endl;
    cout << "Movimientos: " << movI << endl;

    // ESCENARIO 2: MEJOR CASO
    int mejor[n] = {20, 15, 12, 10, 8, 5, 3};

    int mejorS[n], mejorI[n];
    int cS2 = 0, eS2 = 0;
    int cI2 = 0, mI2 = 0;

    copiarArreglo(mejor, mejorS, n);
    copiarArreglo(mejor, mejorI, n);

    seleccion(mejorS, n, cS2, eS2);
    insercion(mejorI, n, cI2, mI2);

    cout << "\n============================================" << endl;
    cout << "       ESCENARIO 2: MEJOR CASO" << endl;
    cout << "         GASTOS YA ORDENADOS" << endl;
    cout << "============================================" << endl;

    cout << "\nSELECCION:" << endl;
    cout << "Comparaciones: " << cS2 << endl;
    cout << "Intercambios: " << eS2 << endl;

    cout << "\nINSERCION:" << endl;
    cout << "Comparaciones: " << cI2 << endl;
    cout << "Movimientos: " << mI2 << endl;

    // ESCENARIO 3: PEOR CASO
    int peor[n] = {3, 5, 8, 10, 12, 15, 20};

    int peorS[n], peorI[n];
    int cS3 = 0, eS3 = 0;
    int cI3 = 0, mI3 = 0;

    copiarArreglo(peor, peorS, n);
    copiarArreglo(peor, peorI, n);

    seleccion(peorS, n, cS3, eS3);
    insercion(peorI, n, cI3, mI3);

    cout << "\n============================================" << endl;
    cout << "       ESCENARIO 3: PEOR CASO" << endl;
    cout << "        GASTOS EN ORDEN INVERSO" << endl;
    cout << "============================================" << endl;

    cout << "\nSELECCION:" << endl;
    cout << "Comparaciones: " << cS3 << endl;
    cout << "Intercambios: " << eS3 << endl;

    cout << "\nINSERCION:" << endl;
    cout << "Comparaciones: " << cI3 << endl;
    cout << "Movimientos: " << mI3 << endl;

    // INTERPRETACION FINAL
    cout << "\n============================================" << endl;
    cout << "     INTERPRETACION DE LOS RESULTADOS" << endl;
    cout << "============================================" << endl;

    cout << "\n1. CASO ORIGINAL:" << endl;
    cout << "Seleccion realizo " << compS << " comparaciones";
    cout << " y " << interS << " intercambios." << endl;

    cout << "Insercion realizo " << compI << " comparaciones";
    cout << " y " << movI << " movimientos." << endl;

    cout << "\n2. MEJOR CASO:" << endl;
    cout << "Las notas de gastos ya estaban ordenadas." << endl;
    cout << "Seleccion realizo " << cS2 << " comparaciones";
    cout << " y " << eS2 << " intercambios." << endl;

    cout << "Insercion realizo " << cI2 << " comparaciones";
    cout << " y " << mI2 << " movimientos." << endl;

    cout << "\n3. PEOR CASO:" << endl;
    cout << "Los gastos estaban en orden inverso." << endl;
    cout << "Seleccion realizo " << cS3 << " comparaciones";
    cout << " y " << eS3 << " intercambios." << endl;

    cout << "Insercion realizo " << cI3 << " comparaciones";
    cout << " y " << mI3 << " movimientos." << endl;

    cout << "\nCONCLUSION GENERAL:" << endl;
    cout << "Seleccion mantiene la misma cantidad de";
    cout << " comparaciones para los tres escenarios." << endl;

    cout << "Insercion aprovecha mejor los datos cuando";
    cout << " ya estan ordenados y necesita mas trabajo";
    cout << " cuando estan en orden inverso." << endl;

    cout << "\n============================================" << endl;
    cout << "             FIN DEL PROGRAMA" << endl;
    cout << "============================================" << endl;

    return 0;
}

// FUNCION PARA COPIAR ARREGLOS
void copiarArreglo(int origen[], int destino[], int n)
{
    for (int i = 0; i < n; i++)
    {
        destino[i] = origen[i];
    }
}

// METODO DE ORDENAMIENTO POR SELECCION
void seleccion(int gastos[], int n, int &comparaciones, int &intercambios)
{
    int i, j, mayor, aux;

    for (i = 0; i < n - 1; i++)
    {
        mayor = i;

        for (j = i + 1; j < n; j++)
        {
            comparaciones++;

            if (gastos[j] > gastos[mayor])
            {
                mayor = j;
            }
        }

        if (mayor != i)
        {
            aux = gastos[i];
            gastos[i] = gastos[mayor];
            gastos[mayor] = aux;

            intercambios++;
        }
    }
}

// METODO DE ORDENAMIENTO POR INSERCION
void insercion(int gastos[], int n, int &comparaciones, int &movimientos)
{
    int i, j, aux;

    for (i = 1; i < n; i++)
    {
        aux = gastos[i];
        j = i - 1;

        while (j >= 0)
        {
            comparaciones++;

            if (gastos[j] < aux)
            {
                gastos[j + 1] = gastos[j];
                movimientos++;
                j--;
            }
            else
            {
                break;
            }
        }

        gastos[j + 1] = aux;
        movimientos++;
    }
}

// FUNCION PARA MOSTRAR EL ARREGLO
void mostrarArreglo(int gastos[], int n)
{
    for (int i = 0; i < n; i++)
    {
        cout << i + 1 << ". S/ " << gastos[i] << endl;
    }
}

// FUNCION DE BUSQUEDA SECUENCIAL
void buscarMayor(int gastos[], int n, string dias[], int &comparaciones)
{
    int mayor = gastos[0];
    int posicion = 0;

    for (int i = 0; i < n; i++)
    {
        comparaciones++;

        if (gastos[i] > mayor)
        {
            mayor = gastos[i];
            posicion = i;
        }
    }

    cout << "Dia con mayor gasto: " << dias[posicion] << endl;
    cout << "Gasto mas alto: S/ " << mayor << endl;
    cout << "Comparaciones realizadas: " << comparaciones << endl;
}

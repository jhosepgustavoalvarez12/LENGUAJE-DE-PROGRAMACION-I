#include <iostream>
#include <iomanip>
#include <string>

using namespace std;

// ESTRUCTURA DE LOS PLATOS
struct Plato
{
    string nombre;
    float precio;
    int unidades;
    float ingreso;
};

// PROTOTIPOS DE FUNCIONES
void calcularIngresos(Plato platos[], int n);
void burbuja(Plato platos[], int n, int &comparaciones,
             int &intercambios, int &pasadas);
void mostrarRanking(Plato platos[], int n);
void mostrarEstadisticas(Plato platos[], int n);
void buscarNombre(Plato platos[], int n, string nombre);
void buscarMenor250(Plato platos[], int n);
void copiarArreglo(Plato origen[], Plato destino[], int n);

int main()
{
    const int n = 8;

    // DATOS ORIGINALES
    Plato original[n] = {
        {"Aji de gallina", 8, 45, 0},
        {"Chairo", 5, 60, 0},
        {"Trucha frita", 12, 25, 0},
        {"Lomo saltado", 10, 50, 0},
        {"Sopa de quinua", 4, 70, 0},
        {"Pollo broaster", 9, 40, 0},
        {"Cuy chactado", 25, 8, 0},
        {"Tallarin saltado", 7, 30, 0}
    };

    Plato ranking[n];
    Plato mejor[n];
    Plato peor[n];

    int comparaciones = 0;
    int intercambios = 0;
    int pasadas = 0;

    // CALCULAR INGRESOS
    calcularIngresos(original, n);

    cout << "================================================" << endl;
    cout << "       EL MENU DEL COMEDOR UNIVERSITARIO" << endl;
    cout << "             METODO BURBUJA" << endl;
    cout << "================================================" << endl;

    cout << "\nGASTOS E INGRESOS ORIGINALES" << endl;
    cout << "------------------------------------------------" << endl;

    for (int i = 0; i < n; i++)
    {
        cout << i + 1 << ". " << original[i].nombre
             << " | Precio: S/ " << original[i].precio
             << " | Unidades: " << original[i].unidades
             << " | Ingreso: S/ " << original[i].ingreso
             << endl;
    }

    // COPIAR DATOS PARA EL RANKING
    copiarArreglo(original, ranking, n);

    // ORDENAMIENTO POR BURBUJA
    burbuja(ranking, n, comparaciones, intercambios, pasadas);

    cout << "\n\n================================================" << endl;
    cout << "          RANKING DE MAYOR A MENOR" << endl;
    cout << "================================================" << endl;

    mostrarRanking(ranking, n);

    // ESTADISTICAS
    mostrarEstadisticas(ranking, n);

    // BUSQUEDA SECUENCIAL POR NOMBRE
    cout << "\n\n================================================" << endl;
    cout << "           BUSQUEDA SECUENCIAL" << endl;
    cout << "================================================" << endl;

    cout << "\nBUSQUEDA 1: PLATO EXISTENTE" << endl;
    buscarNombre(original, n, "Trucha frita");

    cout << "\nBUSQUEDA 2: PLATO NO EXISTENTE" << endl;
    buscarNombre(original, n, "Arroz chaufa");

    // BUSCAR PRIMER INGRESO MENOR A 250
    cout << "\nBUSQUEDA DEL PRIMER INGRESO MENOR A S/ 250" << endl;
    buscarMenor250(ranking, n);

    // COSTO DEL ALGORITMO ORIGINAL
    cout << "\n\n================================================" << endl;
    cout << "          COSTO DEL ALGORITMO ORIGINAL" << endl;
    cout << "================================================" << endl;

    cout << "Comparaciones: " << comparaciones << endl;
    cout << "Intercambios: " << intercambios << endl;
    cout << "Pasadas: " << pasadas << endl;

    // ESCENARIO 2: MEJOR CASO
    copiarArreglo(ranking, mejor, n);

    int cMejor = 0, iMejor = 0, pMejor = 0;

    burbuja(mejor, n, cMejor, iMejor, pMejor);

    cout << "\n\n================================================" << endl;
    cout << "             ESCENARIO 2: MEJOR CASO" << endl;
    cout << "                YA ORDENADO" << endl;
    cout << "================================================" << endl;

    mostrarRanking(mejor, n);

    cout << "\nComparaciones: " << cMejor << endl;
    cout << "Intercambios: " << iMejor << endl;
    cout << "Pasadas: " << pMejor << endl;

    // ESCENARIO 3: PEOR CASO
    for (int i = 0; i < n; i++)
    {
        peor[i] = ranking[n - 1 - i];
    }

    int cPeor = 0, iPeor = 0, pPeor = 0;

    burbuja(peor, n, cPeor, iPeor, pPeor);

    cout << "\n\n================================================" << endl;
    cout << "             ESCENARIO 3: PEOR CASO" << endl;
    cout << "               ORDEN INVERTIDO" << endl;
    cout << "================================================" << endl;

    mostrarRanking(peor, n);

    cout << "\nComparaciones: " << cPeor << endl;
    cout << "Intercambios: " << iPeor << endl;
    cout << "Pasadas: " << pPeor << endl;

    // INTERPRETACION FINAL
    cout << "\n\n================================================" << endl;
    cout << "        INTERPRETACION DE LOS RESULTADOS" << endl;
    cout << "================================================" << endl;

    cout << "\n1. CASO ORIGINAL:" << endl;
    cout << "Se realizaron " << comparaciones << " comparaciones, "
         << intercambios << " intercambios y "
         << pasadas << " pasadas." << endl;

    cout << "Los platos fueron ordenados segun sus ingresos.";
    cout << endl;

    cout << "\n2. MEJOR CASO:" << endl;
    cout << "Los platos ya estaban ordenados." << endl;
    cout << "Solo se realizaron " << cMejor
         << " comparaciones y " << iMejor
         << " intercambios." << endl;

    cout << "La bandera permitio detener el algoritmo";
    cout << " despues de una pasada." << endl;

    cout << "\n3. PEOR CASO:" << endl;
    cout << "Los platos estaban en orden inverso." << endl;
    cout << "Se realizaron " << cPeor
         << " comparaciones y " << iPeor
         << " intercambios." << endl;

    cout << "El algoritmo necesito mas pasadas para";
    cout << " completar el ordenamiento." << endl;

    cout << "\nCONCLUSION GENERAL:" << endl;
    cout << "El plato que genera mayor ingreso no siempre";
    cout << " es el que vende mas unidades." << endl;

    cout << "El ordenamiento burbuja con bandera permite";
    cout << " identificar los platos mas rentables y";
    cout << " reducir operaciones cuando los datos";
    cout << " ya se encuentran ordenados." << endl;

    cout << "\n================================================" << endl;
    cout << "                FIN DEL PROGRAMA" << endl;
    cout << "================================================" << endl;

    return 0;
}

// FUNCION PARA CALCULAR LOS INGRESOS
void calcularIngresos(Plato platos[], int n)
{
    for (int i = 0; i < n; i++)
    {
        platos[i].ingreso = platos[i].precio * platos[i].unidades;
    }
}

// FUNCION DE ORDENAMIENTO BURBUJA CON BANDERA
void burbuja(Plato platos[], int n, int &comparaciones,
             int &intercambios, int &pasadas)
{
    int i = 0;
    int j;
    int bandera = 1;

    Plato aux;

    while (i < n - 1 && bandera == 1)
    {
        bandera = 0;
        pasadas++;

        for (j = 0; j < n - 1 - i; j++)
        {
            comparaciones++;

            // PRIMER CRITERIO: MAYOR INGRESO
            // SEGUNDO CRITERIO: MAYOR CANTIDAD VENDIDA
            if (platos[j].ingreso < platos[j + 1].ingreso ||
               (platos[j].ingreso == platos[j + 1].ingreso &&
                platos[j].unidades < platos[j + 1].unidades))
            {
                aux = platos[j];
                platos[j] = platos[j + 1];
                platos[j + 1] = aux;

                intercambios++;
                bandera = 1;
            }
        }

        i++;
    }
}

// FUNCION PARA MOSTRAR EL RANKING
void mostrarRanking(Plato platos[], int n)
{
    for (int i = 0; i < n; i++)
    {
        cout << i + 1 << ". " << platos[i].nombre
             << " | Ingreso: S/ " << fixed << setprecision(2)
             << platos[i].ingreso
             << " | Unidades: " << platos[i].unidades
             << endl;
    }
}

// FUNCION PARA MOSTRAR ESTADISTICAS
void mostrarEstadisticas(Plato platos[], int n)
{
    float total = 0;
    float promedio;
    int unidadesTotal = 0;
    int supera = 0;

    int mayorVenta = platos[0].unidades;
    string platoMasVendido = platos[0].nombre;

    for (int i = 0; i < n; i++)
    {
        total += platos[i].ingreso;
        unidadesTotal += platos[i].unidades;

        if (platos[i].unidades > mayorVenta)
        {
            mayorVenta = platos[i].unidades;
            platoMasVendido = platos[i].nombre;
        }
    }

    promedio = total / n;

    for (int i = 0; i < n; i++)
    {
        if (platos[i].ingreso > promedio)
        {
            supera++;
        }
    }

    cout << "\n------------------------------------------------" << endl;
    cout << "             ESTADISTICAS GENERALES" << endl;
    cout << "------------------------------------------------" << endl;

    cout << "Ingreso total: S/ " << fixed << setprecision(2)
         << total << endl;

    cout << "Promedio de ingresos: S/ " << promedio << endl;

    cout << "Platos que superan el promedio: " << supera << endl;

    cout << "Unidades totales vendidas: " << unidadesTotal << endl;

    cout << "Plato mas vendido: " << platoMasVendido << endl;

    cout << "Unidades del plato mas vendido: " << mayorVenta << endl;
}

// FUNCION PARA BUSCAR UN PLATO POR NOMBRE
void buscarNombre(Plato platos[], int n, string nombre)
{
    int encontrado = 0;
    int i = 0;
    int iteracion = 0;

    while (i < n && encontrado == 0)
    {
        iteracion++;

        if (platos[i].nombre == nombre)
        {
            encontrado = 1;

            cout << "Plato encontrado: " << platos[i].nombre << endl;
            cout << "Precio: S/ " << platos[i].precio << endl;
            cout << "Unidades vendidas: " << platos[i].unidades << endl;
            cout << "Ingreso: S/ " << platos[i].ingreso << endl;
            cout << "Indice: " << i << endl;
            cout << "Iteraciones: " << iteracion << endl;
        }

        i++;
    }

    if (encontrado == 0)
    {
        cout << "El plato " << nombre << " no existe." << endl;
        cout << "Iteraciones realizadas: " << iteracion << endl;
    }
}

// FUNCION PARA BUSCAR EL PRIMER INGRESO MENOR A 250
void buscarMenor250(Plato platos[], int n)
{
    int i = 0;
    int encontrado = 0;
    int iteraciones = 0;

    while (i < n && encontrado == 0)
    {
        iteraciones++;

        if (platos[i].ingreso < 250)
        {
            encontrado = 1;

            cout << "Primer plato encontrado: "
                 << platos[i].nombre << endl;

            cout << "Ingreso: S/ " << platos[i].ingreso << endl;

            cout << "Posicion en el ranking: " << i + 1 << endl;

            cout << "Iteraciones: " << iteraciones << endl;
        }

        i++;
    }

    if (encontrado == 0)
    {
        cout << "No existen platos con ingreso menor a S/ 250." << endl;
    }
}

// FUNCION PARA COPIAR ARREGLOS
void copiarArreglo(Plato origen[], Plato destino[], int n)
{
    for (int i = 0; i < n; i++)
    {
        destino[i] = origen[i];
    }
}
//CODIGO CON MENU DE SELECCION DE PREFERENCIA PARA EL TIPO DE METODO 
//DE ORDENAMIENTO EL CUAL SE QUIERE REALIZAR 

#include <iostream>
using namespace std;

// ==========================================
// FUNCIONES PROTOTIPO
// ==========================================

void ingresar(int a[], int n);
void mostrar(int a[], int n);

void seleccion(int a[], int n);
void burbuja(int a[], int n);
void insercion(int a[], int n);
void shell(int a[], int n);

int particion(int a[], int inicio, int fin, int n);
void quickSort(int a[], int inicio, int fin, int n);

// ==========================================
// FUNCION PRINCIPAL
// ==========================================

int main()
{
    int a[100], n, opcion;
    char respuesta;

    do
    {
        cout << "\n==========================================";
        cout << "\n       SISTEMA DE ORDENAMIENTO";
        cout << "\n==========================================";
        cout << "\n1. ORDENAMIENTO POR SELECCION";
        cout << "\n2. ORDENAMIENTO BURBUJA";
        cout << "\n3. ORDENAMIENTO POR INSERCION";
        cout << "\n4. INSERCION CON INCREMENTO (SHELL)";
        cout << "\n5. ORDENAMIENTO RAPIDO (QUICK SORT)";
        cout << "\n6. SALIR";
        cout << "\n==========================================";

        cout << "\nSeleccione el metodo: ";
        cin >> opcion;

        switch(opcion)
        {
            case 1:
                cout << "\nMETODO DE ORDENAMIENTO POR SELECCION";
                break;

            case 2:
                cout << "\nMETODO DE ORDENAMIENTO BURBUJA";
                break;

            case 3:
                cout << "\nMETODO DE ORDENAMIENTO POR INSERCION";
                break;

            case 4:
                cout << "\nMETODO DE INSERCION CON INCREMENTO SHELL";
                break;

            case 5:
                cout << "\nMETODO DE ORDENAMIENTO QUICK SORT";
                break;

            case 6:
                cout << "\nSALIENDO DEL PROGRAMA...";
                return 0;

            default:
                cout << "\nOPCION INCORRECTA.";
                break;
        }

        if(opcion >= 1 && opcion <= 5)
        {
            cout << "\n\nCuantos numeros desea ingresar: ";
            cin >> n;

            if(n < 1 || n > 100)
            {
                cout << "\nCANTIDAD NO VALIDA.";
            }
            else
            {
                ingresar(a, n);

                cout << "\nARREGLO ORIGINAL: ";
                mostrar(a, n);

                switch(opcion)
                {
                    case 1:
                        seleccion(a, n);
                        break;

                    case 2:
                        burbuja(a, n);
                        break;

                    case 3:
                        insercion(a, n);
                        break;

                    case 4:
                        shell(a, n);
                        break;

                    case 5:
                        quickSort(a, 0, n - 1, n);
                        break;
                }

                cout << "\n================================";
                cout << "\nARREGLO FINAL ORDENADO: ";
                mostrar(a, n);
                cout << "================================\n";
            }
        }

        cout << "\nDESEA SEGUIR UTILIZANDO EL PROGRAMA? (S/N): ";
        cin >> respuesta;

    } while(respuesta == 'S' || respuesta == 's');

    cout << "\nGRACIAS POR UTILIZAR EL PROGRAMA.";

    return 0;
}

// ==========================================
// FUNCION PARA INGRESAR LOS DATOS
// ==========================================

void ingresar(int a[], int n)
{
    for(int i = 0; i < n; i++)
    {
        cout << "Ingrese el numero [" << i << "]: ";
        cin >> a[i];
    }
}

// ==========================================
// FUNCION PARA MOSTRAR EL ARREGLO
// ==========================================

void mostrar(int a[], int n)
{
    for(int i = 0; i < n; i++)
    {
        cout << a[i] << " ";
    }
    cout << endl;
}

// ==========================================
// 1. METODO DE ORDENAMIENTO POR SELECCION
// ==========================================

void seleccion(int a[], int n)
{
    int menor, aux;

    cout << "\n========== PRUEBA DE ESCRITORIO ==========";

    for(int i = 0; i < n - 1; i++)
    {
        menor = i;

        cout << "\n\nPASADA " << i + 1;
        cout << "\nPosicion inicial del menor: " << menor;
        cout << "\nValor menor actual: " << a[menor];

        for(int j = i + 1; j < n; j++)
        {
            cout << "\n\nj = " << j;
            cout << ": " << a[j] << " < " << a[menor] << "? ";

            if(a[j] < a[menor])
            {
                menor = j;

                cout << "SI";
                cout << " -> Nuevo menor = " << a[menor];
                cout << " -> Posicion = " << menor;
            }
            else
            {
                cout << "NO -> Se mantiene el menor";
            }
        }

        cout << "\n\nIntercambio de posiciones ";
        cout << i << " y " << menor;

        if(menor != i)
        {
            aux = a[i];
            a[i] = a[menor];
            a[menor] = aux;

            cout << " -> REALIZADO";
        }
        else
        {
            cout << " -> SIN INTERCAMBIO";
        }

        cout << "\nResultado de la pasada: ";
        mostrar(a, n);
    }
}

// ==========================================
// 2. METODO DE ORDENAMIENTO BURBUJA
// ==========================================

void burbuja(int a[], int n)
{
    int aux;

    cout << "\n========== PRUEBA DE ESCRITORIO ==========";

    for(int i = 0; i < n - 1; i++)
    {
        cout << "\n\nPASADA " << i + 1;

        for(int j = 0; j < n - 1 - i; j++)
        {
            cout << "\n\nj = " << j;
            cout << ": " << a[j] << " > " << a[j + 1] << "? ";

            if(a[j] > a[j + 1])
            {
                aux = a[j];
                a[j] = a[j + 1];
                a[j + 1] = aux;

                cout << "SI -> INTERCAMBIO";
            }
            else
            {
                cout << "NO -> SIN INTERCAMBIO";
            }

            cout << "\nArreglo: ";
            mostrar(a, n);
        }

        cout << "\nFIN DE PASADA " << i + 1;
        cout << "\nResultado: ";
        mostrar(a, n);
    }
}

// ==========================================
// 3. METODO DE ORDENAMIENTO POR INSERCION
// ==========================================

void insercion(int a[], int n)
{
    int aux, j;

    cout << "\n========== PRUEBA DE ESCRITORIO ==========";

    for(int i = 1; i < n; i++)
    {
        aux = a[i];
        j = i - 1;

        cout << "\n\nPASADA " << i;
        cout << "\nElemento a insertar = " << aux;
        cout << "\ni = " << i;
        cout << "\nj = " << j;

        while(j >= 0)
        {
            cout << "\n\nComparacion: ";
            cout << a[j] << " > " << aux << "? ";

            if(a[j] > aux)
            {
                a[j + 1] = a[j];

                cout << "SI -> DESPLAZAMIENTO";

                cout << "\nArreglo: ";
                mostrar(a, n);

                j--;
                cout << "Nuevo j = " << j;
            }
            else
            {
                cout << "NO -> SE DETIENE";
                break;
            }
        }

        a[j + 1] = aux;

        cout << "\nInsercion de " << aux;
        cout << " en la posicion " << j + 1;

        cout << "\nResultado de la pasada: ";
        mostrar(a, n);
    }
}

// ==========================================
// 4. METODO DE INSERCION CON INCREMENTO
//    SHELL SORT
// ==========================================

void shell(int a[], int n)
{
    int salto, aux, j;

    cout << "\n========== PRUEBA DE ESCRITORIO ==========";

    for(salto = n / 2; salto > 0; salto = salto / 2)
    {
        cout << "\n\n================================";
        cout << "\nINCREMENTO (SALTO) = " << salto;
        cout << "\n================================";

        for(int i = salto; i < n; i++)
        {
            aux = a[i];
            j = i;

            cout << "\n\nElemento seleccionado = " << aux;
            cout << "\ni = " << i;
            cout << "\nj = " << j;

            while(j >= salto)
            {
                cout << "\n\nComparacion: ";
                cout << a[j - salto] << " > " << aux << "? ";

                if(a[j - salto] > aux)
                {
                    a[j] = a[j - salto];

                    cout << "SI -> DESPLAZAMIENTO";

                    cout << "\nArreglo: ";
                    mostrar(a, n);

                    j = j - salto;

                    cout << "Nuevo j = " << j;
                }
                else
                {
                    cout << "NO -> SE DETIENE";
                    break;
                }
            }

            a[j] = aux;

            cout << "\nInsercion de " << aux;
            cout << " en la posicion " << j;

            cout << "\nResultado: ";
            mostrar(a, n);
        }
    }
}

// ==========================================
// 5. METODO DE ORDENAMIENTO QUICK SORT
// ==========================================

int particion(int a[], int inicio, int fin, int n)
{
    int pivote = a[fin];
    int i = inicio - 1;
    int aux;

    cout << "\n\n================================";
    cout << "\nNUEVA PARTICION";
    cout << "\nTramo [" << inicio << "," << fin << "]";
    cout << "\nPivote = " << pivote;
    cout << "\ni = " << i;

    for(int j = inicio; j < fin; j++)
    {
        cout << "\n\nj = " << j << ": ";
        cout << a[j] << " <= " << pivote << "? ";

        if(a[j] <= pivote)
        {
            i++;

            cout << "SI -> i = " << i;

            if(i != j)
            {
                aux = a[i];
                a[i] = a[j];
                a[j] = aux;

                cout << " -> INTERCAMBIO";
            }
            else
            {
                cout << " -> SIN INTERCAMBIO";
            }
        }
        else
        {
            cout << "NO -> i = " << i;
        }

        cout << "\nArreglo: ";
        mostrar(a, n);
    }

    cout << "\n\nP = i + 1";
    cout << "\nP = " << i << " + 1";

    aux = a[i + 1];
    a[i + 1] = a[fin];
    a[fin] = aux;

    cout << "\nP = " << i + 1;

    cout << "\nResultado de particion: ";
    mostrar(a, n);

    return i + 1;
}

// ==========================================
// FUNCION RECURSIVA QUICK SORT
// ==========================================

void quickSort(int a[], int inicio, int fin, int n)
{
    if(inicio < fin)
    {
        int p = particion(a, inicio, fin, n);

        cout << "\nPivote colocado en posicion: " << p;

        cout << "\n\nOrdenando tramo izquierdo...";

        quickSort(a, inicio, p - 1, n);

        cout << "\nOrdenando tramo derecho...";

        quickSort(a, p + 1, fin, n);
    }
}
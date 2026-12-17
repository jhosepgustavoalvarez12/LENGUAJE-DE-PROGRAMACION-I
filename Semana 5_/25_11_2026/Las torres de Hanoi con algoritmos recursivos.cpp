#include <iostream>
using namespace std;

// Funcion recursiva para resolver las Torres de Hanoi
int hanoi(int n, char origen, char auxiliar, char destino)
{
    int movimientos = 0;

    if (n == 1)
    {
        cout << "Mover disco 1 desde " << origen
             << " hasta " << destino << endl;

        return 1;
    }
    else
    {
        // Mover n-1 discos al auxiliar
        movimientos += hanoi(n - 1, origen, destino, auxiliar);

        // Mover el disco mas grande al destino
        cout << "Mover disco " << n << " desde "
             << origen << " hasta " << destino << endl;

        movimientos++;

        // Mover n-1 discos del auxiliar al destino
        movimientos += hanoi(n - 1, auxiliar, origen, destino);

        return movimientos;
    }
}

// Funcion principal
int main()
{
    int n, total;

    cout << "====== TORRES DE HANOI ======" << endl;

    cout << "Ingrese la cantidad de discos: ";
    cin >> n;

    if (n > 0)
    {
        cout << "\nMOVIMIENTOS PARA RESOLVER HANOI:" << endl;

        total = hanoi(n, 'A', 'B', 'C');

        cout << "\nTotal de movimientos: " << total << endl;
    }
    else
    {
        cout << "\nIngrese una cantidad mayor que cero.";
    }

    return 0;
}
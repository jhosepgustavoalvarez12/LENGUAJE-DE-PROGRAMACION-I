//Trabajo historia de la serie de fibonacci
// Serie de Fivonacci 

#include <iostream>

using namespace std; 

int fibonacci(int n)
{
    if (n == 0)
    {
        return 0;
    }
    else if (n == 1)
    {
        return 1;
    }
    else
    {
        return fibonacci(n - 1) + fibonacci(n - 2);
    }
}

// Funcion principal
int main()
{
    int n, i;

    cout << "====== SERIE DE FIBONACCI ======" << endl;

    cout << "Ingrese la cantidad de terminos: ";
    cin >> n;

    if (n > 0)
    {
        cout << "\nSERIE DE FIBONACCI:" << endl;

        for (i = 0; i < n; i++)
        {
            cout << fibonacci(i) << " ";
        }
    }
    else
    {
        cout << "\nIngrese una cantidad mayor que cero.";
    }

    cout << endl;

    return 0;
}
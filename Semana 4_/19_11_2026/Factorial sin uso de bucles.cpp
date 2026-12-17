#include <iostream>
using namespace std;

// Funcion prototipo
long long factorial(int n);

// Funcion recursiva
long long factorial(int n)
{
    if (n == 0 || n == 1)
    {
        return 1;
    }
    else
    {
        return n * factorial(n - 1);
    }
}

int main()
{
    int n;

    cout << "================================" << endl;
    cout << "     FACTORIAL RECURSIVO" << endl;
    cout << "================================" << endl;

    cout << "Ingrese un numero: ";
    cin >> n;

    if (n < 0 || n > 20)
    {
        cout << "Ingrese un numero entre 0 y 20." << endl;
    }
    else
    {
        cout << "\nEl factorial de " << n
             << " es: " << factorial(n) << endl;
    }

    return 0;
}
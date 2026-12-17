
#include <iostream>
#include <string>
#include <cctype>
using namespace std;

// Funcion para invertir y validar numero capicua
int capicua(int numero)
{
    int original, invertido = 0, digito;

    original = numero;

    if(numero < 0)
    {
        return 0;
    }

    while(numero > 0)
    {
        digito = numero % 10;
        invertido = invertido * 10 + digito;
        numero = numero / 10;
    }

    cout << "Numero invertido: " << invertido << endl;

    if(original == invertido)
    {
        return 1;
    }
    else
    {
        return 0;
    }
}

// Funcion para validar oracion palindromo
int palindromo(string oracion)
{
    string texto = "";

    for(int i = 0; i < oracion.length(); i++)
    {
        if(isalnum(oracion[i]))
        {
            texto += tolower(oracion[i]);
        }
    }

    string invertido = "";

    for(int i = texto.length() - 1; i >= 0; i--)
    {
        invertido += texto[i];
    }

    cout << "Oracion invertida: " << invertido << endl;

    if(texto == invertido)
    {
        return 1;
    }
    else
    {
        return 0;
    }
}

int main()
{
    int opcion, numero;
    string oracion;

    do
    {
        cout << "\n========== MENU PRINCIPAL ==========" << endl;
        cout << "1. Numero capicua" << endl;
        cout << "2. Oracion palindromo" << endl;
        cout << "3. Salir" << endl;
        cout << "====================================" << endl;

        cout << "Ingrese una opcion: ";
        cin >> opcion;

        if(opcion == 1)
        {
            cout << "\nIngrese un numero: ";
            cin >> numero;

            if(capicua(numero) == 1)
            {
                cout << "El numero ES CAPICUA." << endl;
            }
            else
            {
                cout << "El numero NO ES CAPICUA." << endl;
            }
        }
        else if(opcion == 2)
        {
            cin.ignore();

            cout << "\nIngrese una oracion: ";
            getline(cin, oracion);

            if(palindromo(oracion) == 1)
            {
                cout << "La oracion ES PALINDROMO." << endl;
            }
            else
            {
                cout << "La oracion NO ES PALINDROMO." << endl;
            }
        }
        else if(opcion == 3)
        {
            cout << "\nPrograma finalizado." << endl;
        }
        else
        {
            cout << "\nOpcion incorrecta." << endl;
        }

    }while(opcion != 3);

    return 0;
}

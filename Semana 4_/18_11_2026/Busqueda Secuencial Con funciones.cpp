#include <iostream>

using namespace std;

// FUNCIONES PROTOTIPO
int ingresar(int numeros[], int n);
int mostrar(int numeros[], int n);
int buscar(int numeros[], int n, int dato);

int main()
{
    int n, numeros[77], dato;

    cout<<"-----------BUSQUEDA SECUENCIAL------------"<<endl;

    cout<<"Cantidad de numeros a ingresar: ";
    cin>>n;

    ingresar(numeros, n);

    mostrar(numeros, n);

    cout<<"\nIngrese el dato a buscar: "<<endl;
    cin>>dato;

    buscar(numeros, n, dato);

    return 0;
}


int ingresar(int numeros[], int n)
{
    int i;

    for(i=0; i<n; i++)
    {
        cout<<"Ingrese el numero "<<i+1<<": ";
        cin>>numeros[i];
    }

    return 0;
}


int mostrar(int numeros[], int n)
{
    int i;

    cout<<"\nLos numeros ingresados son:"<<endl;

    for(i=0; i<n; i++)
    {
        cout<<numeros[i]<<" "<<endl;
    }

    return 0;
}


int buscar(int numeros[], int n, int dato)
{
    int i;

    for(i=0; i<n; i++)
    {
        if(dato == numeros[i])
        {
            cout<<"\nNumero encontrado: "<<dato<<endl;
            cout<<"Indice: "<<i<<endl;
            cout<<"Iteracion: "<<i+1<<endl;
            break;
        }
    }

    if(i==n)
    {
        cout<<"\nEl numero buscado no existe en la base de datos"<<endl;
    }

    return 0;
}
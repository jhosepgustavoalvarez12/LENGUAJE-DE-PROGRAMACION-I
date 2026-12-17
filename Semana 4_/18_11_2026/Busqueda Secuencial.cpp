
#include <iostream>

using namespace std; 

int Datos(int arre[], int n);
int Busqueda(int arre[], int n, int buscar);

int Datos(int arre[], int n)
{
	int i; 
	
	for(i = 0; i < n; i++)
    {
        cout << "Indice  [" << i << "]  = "
             << arre[i] << endl;
    }

    return 0;
}

int Busqueda(int arre[], int n, int buscar) 
{
	int indice = -1;
    int iteracion = 0;

    cout<<"Buscando"<<endl; 

    for(int i = 0; i < n; i++)
    {
        iteracion++;

        cout << "\nIteracion: " << iteracion;
        cout << " Indice: " << i;
        cout << " Numero: " << arreglo[i];

        if(arreglo[i] == buscar)
        {
            indice = i;
            cout << " | ENCONTRADO" << endl;
            break;
        }
        else
        {
            cout << " | NO ENCONTRADO" << endl;
        }
    }


    }

    cout << "======================================" << endl;

    return indice;
}

int main()
{
	int arre[5] ={64 ,25,12,22,11}, n=5, buscar=22; 
	
	int 
	cout<<"------------BUSQUEDA SECUENCIAL-----------"<< endl; 
	
	cout<<"\nArreglo Incial"<<endl; 
	
	Datos(arre, n);
	
	cout<<" Numero a buscar: " << buscar << endl; 	
	
	Busqueda (arre, n, buscar); 
	
	return 0;
}
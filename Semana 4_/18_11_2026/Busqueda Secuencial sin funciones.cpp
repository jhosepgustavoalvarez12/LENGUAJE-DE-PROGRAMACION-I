#include <iostream>

using namespace std; 

int main()
{	
	int n, i, numeros[77], dato; 
	
	
	cout<<"-----------BUSQUEDA SECUENCIAL------------" <<endl; 
	
	cout<<"Cantidad de numeros a ingresar: "; 
	cin>>n; 
	
	
	for(i=0; i<n; i++)
	{
		cout<<"Ingrese el numero "<< i+1 << ":  "; 
		cin>>numeros[i]; 
	}
	
	cout<<"Los numeros ingresados son: "<<endl; 
	for (i=0; i<n; i++) 
	{
		cout<<numeros[i] << " "<<endl;
	}
	cout<<endl; 
	
	cout<<"\nIngrese el dato a buscar"<< endl; 
	cin>>dato; 
	
    for(i=0; i<n; i++)
    {
        if(dato == numeros[i])
        {
            cout<<"Numero encontrado: "<<dato<<endl;
            cout<<"Indice: "<<i<<endl;
            cout<<"Iteracion: "<<i+1<<endl;
            break;
        }
    }

    if(i==n)
    {
        cout<<"El numero buscado no existe en la base de datos"<<endl;
    }


	return 0;
}
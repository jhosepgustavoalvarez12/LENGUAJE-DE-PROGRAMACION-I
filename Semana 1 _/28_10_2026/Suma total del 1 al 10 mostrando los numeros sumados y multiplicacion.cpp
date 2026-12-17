#include <iostream>

using namespace std; 

int CalcularSuma(int);

//Funcion para las operaciones
int CalcularSuma(int n)
{
	int suma=0,  multi, i; 
	
	cout<<"---Los Numeros sumados son---"<< endl; 
	for (i=1; i<=n; i++) 
	{
	
		cout<< i << endl;
	}
		cout<<"-----"<<endl;

	cout<<"-- La multiplicacion es: "<<endl;
	 
	for  (i=1; i<=n; i++) 
	{
		multi=n*i;
		
		cout<< n << "x" << i << " = "<< multi << endl;
	}
	
		cout<<"-------"<<endl;
			
	for (i=1; i<=n; i++) 
	{
		suma+=i;
	}
	
	return suma;
}	

//Salida de lo que se mostrara en pantalla
int main()
{
	cout << "Hello World" << endl; 
	
	int total= CalcularSuma(10); 
	
	cout<< "La Suma Total del 1 al 10 es: "<< total << endl;

		
	return 0;
}

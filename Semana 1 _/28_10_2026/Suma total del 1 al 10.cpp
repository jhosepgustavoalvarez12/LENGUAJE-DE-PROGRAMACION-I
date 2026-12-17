#include <iostream>

using namespace std; 

int CalcularSuma(int);

int CalcularSuma(int n)
{
	int suma=0; 
	
	for(int i=1;i<=n; i++)
		suma+=i;
		 
	return suma;
}

int main()
{
	cout << "Hello World" << endl; 
	
	int total= CalcularSuma(10); 
	
	cout<< "La Suma Total del 1 al 10 es: "<< total << endl;
		
	return 0;
}


#include <iostream>

using namespace std; 

double a, b; 

void CalculadoraBasica(double); 

void CalculadoraBasica(double) 
{	
	cout<< " La Suma es: "<< a+b << endl; 
	cout<< " La resta es: "<< a-b << endl; 
	cout<< " La multipliacion es: "<< a*b << endl; 
	cout<< " La division es: "<< a/b << endl; 
}

int main() 
{
	cout<< "Ingrese el primer valor: " << endl; 
	cin>> a;
	
	cout<< "Ingrese el segundo valor: " << endl; 
	cin>> b;
	 
	cout<< "RESULTADOS" << endl; 
	CalculadoraBasica(a);
	 
	return 0;
}
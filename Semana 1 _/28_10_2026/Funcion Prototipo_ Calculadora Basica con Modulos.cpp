#include <iostream>

using namespace std; 

double a, b; 

void Suma(double); 
void Resta(double); 
void Multiplicacion(double); 
void Division(double); 

void Suma(double) 
{	
	cout<< " La Suma es: "<< a+b << endl; 
}

void Resta(double) 
{	
	cout<< " La Resta es: "<< a-b << endl; 
}

void Multiplicacion(double) 
{	
	cout<< " La Multiplicacion es: "<< a*b << endl; 
}

void Division(double) 
{	
	cout<< " La Division es:  "<< a/b << endl; 
}



int main() 
{
	cout<< "Ingrese el primer valor: " << endl; 
	cin>> a;
	
	cout<< "Ingrese el segundo valor: " << endl; 
	cin>> b;
	 
	cout<< "RESULTADOS" << endl; 
	Suma(a);
	Resta(a);
	Multiplicacion(b);
	Division(a);
	 
	return 0;
}
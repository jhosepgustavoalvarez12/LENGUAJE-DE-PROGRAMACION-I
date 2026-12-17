#include <iostream>

using namespace std; 

int main()
{
	string nombre; 
	int edad; 
	
	cout<< "Ingrese su nombre completo "; 
	getline(cin, nombre);
	
	cout<< " Ingrese su Edad "; 
	cin>> edad; 
	
	
	cout<< "Hola "  << nombre << " tienes " << edad << " años " << endl; 
	
	return 0;
	
	
}
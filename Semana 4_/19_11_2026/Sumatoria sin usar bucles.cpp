#include <iostream>

using namespace std; 

suma(int n)
{
	if (n==0)
		return 0;
	else 
	return suma(n-1)+n; 
}


int main ()
{
	int n; 
	
	cout<< "Ingrese el numero hasta donde quiera la suma"<<endl; 
	cin>> n; 
	
	cout <<"La suma de "<< n << "numeros es: "<< suma(n)<< endl; 
}
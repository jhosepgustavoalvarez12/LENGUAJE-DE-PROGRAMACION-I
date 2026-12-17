#include <iostream>

using namespace std; 

factorial(int n) 
{
	if(n==0) 
		return 1; 
	else 
		return factorial(n-1)*n; 
}

suma(int n)
{
	if (n==0)
		return 0;
	else 
		return suma(n-1)+n; 	
}


int main()
{
	int n ;
	
	cout<< "Ingrese un numero entero y que sea positivo para sacar factorial y sumatoria"<<endl;
	cin>> n;
	
	cout << "El factorial de "<< n << " es: F["<<n<< "] = " << factorial(n) << endl;  
	cout << "La sumatoria de "<< n << " numeros es: " << suma(n) << endl;
	cout << "Su combinado es "<< suma((factorial(n)-1)+factorial(n))<< endl; 
	return 0; 
	
}
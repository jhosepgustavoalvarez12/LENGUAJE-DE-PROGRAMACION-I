#include <iostream>

using namespace std; 

factorial(int n) 
{
	if(n==0) 
		return 1; 
	else 
		return factorial(n-1)*n; 
}

int main()
{
	int n ;
	
	cout<< "Ingrese un numero entero y que sea positivo"<<endl;
	cin>> n;
	
	cout << "El factorial de "<< n << " es: F["<<n<< "] = " << factorial(n) << endl;  
	
	
	return 0; 
	
}
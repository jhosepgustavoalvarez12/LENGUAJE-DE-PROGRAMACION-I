#include <iostream>

using namespace std; 

int n; 

void mostrarTabla(int); 

void mostrarTabla(int) 
{
	int i; 
	for(i=1 ; i<=10 ; i++) 
	{
		cout << n << " x " << i << " = " << n*i << endl; 
	}
}

int main()
{
	cout<< "Ingrese un Numero (1 a 9): "; 
	cin>>n; 
	
	
	cout<< "\nTabla de multiplicar del; "<< n << endl; 
	mostrarTabla(n); 
	
	return 0;
}


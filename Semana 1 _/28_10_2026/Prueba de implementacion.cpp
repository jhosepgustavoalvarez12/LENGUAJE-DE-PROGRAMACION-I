#include <iostream>

using namespace std; 

void ImprimirNumero(int inicio, int fin); 

int main() 
{

	ImprimirNumero(1, 10); 
}

void ImprimirNumero(int inicio, int fin) 
{
	for (int i=inicio; i<=fin; ++i) 
	{
		cout<< i << " "; 	
	}
	
	cout << endl;
}
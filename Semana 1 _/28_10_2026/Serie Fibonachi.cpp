#include <iostream>

using namespace std; 

int CalcularSuma(int);

//Funcion para las operaciones
int CalcularSuma(int n)
{
	int a=0,b=1,c=0, i=1; 
	
	do{
		
	
	c= a+b;
	
	cout<< a << " + "<< b << " = "<< c << endl;
	
	a=b;
	b=c;
	
	i=i+1;
	
} 	while (i<=n);
	
}	

//Salida de lo que se mostrara en pantalla
int main()
{
	int n; 
	
	cout << "Serie Fibonachi" << endl; 
	cout<< "HASTA QUE NUMERO DESEA LA SUMA " <<endl; 
	cin>> n;
	
	int total= CalcularSuma(n); 
	
	cout<< "La suma total es: "<< total << endl;

		
	return 0;
}
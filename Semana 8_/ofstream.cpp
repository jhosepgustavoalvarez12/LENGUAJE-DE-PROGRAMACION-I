#include <iostream>
#include <cstring>
#include <fstream>
using namespace std;

int main() 
{
	ofstream salida("datos.txt");
	
	if (!salida)
	{
		cout << "Error"; 
			return 1;
	}
	
	salida << "Jhosep Gustavo Coronado Alvarez" << endl; 
	salida.close(); 
	

}
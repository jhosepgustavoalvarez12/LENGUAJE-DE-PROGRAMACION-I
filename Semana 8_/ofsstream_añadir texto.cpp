#include <iostream>
#include <cstring>
#include <fstream>
using namespace std;

int main() 
{
	ofstream salida("datos.txt", ios::app); 
	
	if(!salida) {
		cout << "Error";
		return 1;
	}
	
	salida << " Gus Gus " << endl;
	salida.close(); 
}
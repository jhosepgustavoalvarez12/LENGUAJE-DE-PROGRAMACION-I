#include <iostream>
using namespace std;

int main() 
{
    char saludo[5] = {'H','o','l','a','\0'};
    char saludos[] = "Hola";

    cout << saludo << endl;    // Hola
    cout << saludos << endl;   // Hola
	cout << " Tamaño en memoria "<< sizeof(saludos) <<endl;
	for(int i=0; saludos[i]!='\0'; i++)
		cout << " Casilla " << i << " : " << saludos << endl;
    return 0;
}
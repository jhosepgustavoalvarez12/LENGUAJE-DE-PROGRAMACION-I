#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char nombre[30];
    char apellidoM[30];
    char apellidoP[30];
    int nota, edad;
    
    char completo[90];
    
    cout << "Nombre: " << endl; 
    cin.getline(nombre, 30);        // lee hasta 29 caracteres + '\0'
    
    cout << "Apellido Paterno: " << endl;
    cin.getline(apellidoP, 30);
    
    cout << "Apellido Materno: " << endl;
    cin.getline(apellidoM, 30);
    
    cout << "Su edad: "; 
    cin >> edad;
    
    cout << "Nota: "; 
    cin >> nota; 
    
    cout << "Tu nombre tiene " << strlen(nombre) << " letras" << endl;

    strcpy(completo, nombre);       // completo = nombre
    strcat(completo, " ");          // completo = completo + " "
    strcat(completo, apellidoP);    // completo = completo + apellido
    strcat(completo, " ");
    strcat(completo, apellidoM);    
    cout << "Nombre completo: " << completo << endl;
    
    if (strcmp(completo, "Jhosep Gustavo Coronado Alvarez") == 0) {
        cout << "Hola, Gustavo!" << endl;
        cout << "Nombres            " << "A.paterno    " << "A.materno    " << "Edad    " << "Nota" << endl; 
        cout << nombre << "     " << apellidoP << "     " << apellidoM << "      " << edad << "      " << nota << endl; 
    }
    else {
        cout << "No eres Gustavo maldito" << endl;
    }

    return 0;
}
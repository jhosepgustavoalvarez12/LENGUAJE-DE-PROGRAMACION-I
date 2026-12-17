//3RA PREGUNTA: ARREGLOS UNIDIMENSIONALES (vectores)

#include <iostream>

using namespace std;

int ingresoNota(float notas[], int n);
float Promedio(float notas[], int n);
float notaMayor(float notas[], int n);
float notaMenor(float notas[], int n);
int Aprobados(float notas[], int n);

int ingresoNota(float notas[], int n)
{
    int i;

    for(i = 0; i < n; i++)
    	{
       	 cout << "Ingrese la nota del estudiante "<< i + 1 << ":  ";
       	 cin >> notas[i];

		while(notas[i] < 0 || notas[i] > 20)
        	{
            cout << "Nota sin sentido por favor ingrese una nota de 0 a 20: ";
            cin >> notas[i];
        	}
    	}
}


float Promedio(float notas[], int n)
{
    int i;
    float suma = 0, prom;

    for(i = 0; i < n; i++)
    	{
        suma = suma + notas[i];
        
    	}
	
    return suma/n;
}


float notaMayor(float notas[], int n)
{
    int i;
    float mayor = notas[0];

    for(i = 1; i < n; i++)
    {
        if(notas[i] > mayor)
        {
            mayor = notas[i];
        }
    }

    return mayor;
}


float notaMenor(float notas[], int n)
{
    int i;
    float menor = notas[0];

    for(i=1; i < n; i++)
    {
        if(notas[i] < menor)
        {
            menor = notas[i];
        }
    }

    return menor;
}


int Aprobados(float notas[], int n)
{
    int i, contador = 0;

    for(i=0;i < n; i++)
    {
        if(notas[i] >= 10.5)
        	{
            contador=contador+1;
       		 }
    }

    return contador;
}

// MI MAIN DE SALIDA
int main()
{
    int n, aprobados, desaprobados;
    float notas[30], promedio;
	
	cout << "______ARREGLOS UNIDIMENSIONALES (vectores)________"<<endl;
    cout << "              ---REGISTRO DE NOTAS---             " << endl;
    cout << endl;

    cout << "Ingrese la cantidad de estudiantes entre 1-30:  ";
    cin >> n;

    while(n < 1 || n > 30)
    {
        cout << "No valido intente de nuevo (entre 1 y 30): ";
        cin >> n;
    }

    ingresoNota(notas, n);
	promedio = Promedio(notas, n);
    aprobados = Aprobados(notas, n);
    desaprobados = n - aprobados;

    cout << endl;
    
    cout << "----- RESULTADOS FINALES -----" << endl;
    cout << "Promedio general del grupo: " << promedio << endl;
    cout << "Nota mas alta registrada: " << notaMayor(notas, n) << endl;
    cout << "Nota mas baja registrada: " << notaMenor(notas, n) << endl;
    cout << "Alumnos aprobados en total son: " << aprobados << endl;
    cout << "Alumnos desaprobados en total son: " << desaprobados << endl;
    
    cout << ""<<endl;
	cout << "VUELVA PRONTO";
    return 0;
}



//1ERA PREGUNTA: ESTRUCTURA SELECTIVA Y CONTROL DE ACCESO

#include <iostream>

using namespace std;

float BonoCalculo(float sb, int Tantiguedad);
int mostrarResultados(float sb, float bono);

float BonoCalculo(float sb, int Tantiguedad)
{
    float bono;

    if(Tantiguedad >= 10)
    	{
        bono = sb * 0.15;
    	}
    else if(Tantiguedad >= 5)
  		 {
        bono = sb * 0.10;
   		 }
    else if(Tantiguedad >= 1)
   		 {
        bono = sb * 0.05;
   		 }
    else
   		 {
        bono = 0;
   		 }

    return bono;
}

int MostrarDatos(float sb, float bono)
{
    cout << endl;
    cout << "--- RESUMEN DE LOS DATOS PUESTOS ----" << endl;
    cout << "Su sueldo base: S/ " << sb << endl;
    cout << "Bono dado (si paso mas de 1 año): S/ " << bono << endl;
    cout << "Sueldo neto a cobrar: S/ " << sb + bono << endl;
}

//MI MAIN DE SALIDA
int main()
{
    float sb, bono;
    int Tantiguedad;

    cout << "---ESTRUCTURA SELECTIVA Y CONTROL DE ACCESO---" << endl;
    cout << "______________________________________________" << endl;
    cout << endl;

    cout << "Ponga su sueldo base: S/ ";
    cin >> sb;
	
//Para que tenga sentido los datos puestos (While)
	
    while(sb < 0)
    {
        cout << "Ingrese un sueldo valido: S/ ";
        cin >> sb;
    }

    cout << "Ingrese el tiempo de antiguedad: ";
    cin >> Tantiguedad;

    while(Tantiguedad < 0)
    {
        cout << "Ingrese una antiguedad valida: ";
        cin >> Tantiguedad;
    }

    bono = BonoCalculo(sb, Tantiguedad);

    MostrarDatos(sb, bono);

    return 0;
}



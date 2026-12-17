//2DA PREGUNTA: ESTRUCTURAS REPETITIVAS Y VALIDACION DE DATOS

#include <iostream>

using namespace std;

int EntradaDatos();
int consultarSd(float sd);
int retiroDinero(float sd);

int EntradaDatos()
{
    cout << "---- CAJERO AUTOMATICO -----" << endl;
    cout << "1. Consultar tu saldo" << endl;
    cout << "2. Retirar dinero" << endl;
    cout << "3. Salir" << endl;
}


int consultarSd(float sd)
{
    cout << "Su saldo en este momento es de un total de: S/ " << sd << endl;
}


int  retiroDinero(float sd)
{
    float monto;

    cout << "Cuanto dinero desea retirar : S/ ";
    cin >> monto;

    if(monto <= 0)
    	{
    		
        cout << "El monto puesto debe ser mayor que cero ingrese otro valor." << endl;
        
    	}
    else if(monto > sd)
   		 {
        cout << "No dispone de ese dinero (saldo insuficiente)" << endl;
    	}
    else
   		 {
        sd = sd - monto;

        cout << "Su retiro fue realizado." << endl;
        cout << "Saldo sobrante: S/ " << sd << endl;
        
   		 }
}

// MI MAIN PARA LA SALIDA EN PANTALLA
int main()
{
    int opcion;
    float sd = 2000;
	
	cout<< "____BIENVENIDO (ESTRUCTURA REPETITIVA Y VALIDACION DE DATOS)___"<<endl; 
	
    do
    {
        EntradaDatos();

        cout << "Ingrese una opcion: ";
        cin >> opcion;

        switch(opcion)
        {
            case 1:
               	consultarSd(sd);
                	break;

            case 2:
                 retiroDinero(sd);
                	break;

            case 3:
                cout << "Gracias vuelva pronto." << endl;
               		 break;

            default:
                cout << "Su eleccion no es valida." << endl;
        }

        cout << endl;

    }while(opcion != 3);

    return 0;
}


//4TA PREGUNTA: ARREGLOS UNIDIMENSIONALES (control de Inventario)
// stock - existencias

#include <iostream>

using namespace std;

int inStock(int stock[], int n);
int Total(int stock[], int n);
int pMayor(int stock[], int n);
int pMenor(int stock[], int n);
int bajoStock(int stock[], int n, int L);

int inStock(int stock[], int n)
{
    int i;

    for(i = 0; i < n; i++)
   	 	{
        	cout << "Unidades del producto " << i + 1 << ": ";
        	cin >> stock[i];

   		 	while(stock[i] < 0)
        		{
        			
            	cout << "Error, la cantidad no puede ser negativa. Ponga otro valor: "; 
           		 cin >> stock[i];
        		}
    	}	
}


int Total(int stock[], int n)
{
    int i, suma = 0;

    for(i = 0; i < n; i++)
    {
        suma = suma + stock[i];
    }

    return suma;
}


int pMayor(int stock[], int n)
{
    int i, mayor = 0;

    for(i = 1; i < n; i++)
    {
        if(stock[i] > stock[mayor])
        {
            mayor = i;
        }
    }

    return mayor;
}


int pMenor(int stock[], int n)
{
    int i, menor = 0;

    for(i = 1; i < n; i++)
    {
        if(stock[i] < stock[menor])
        {
            menor = i;
        }
    }

    return menor;
}


int bajoStock(int stock[], int n, int L)
{
    int i, contador = 0;

    	for(i = 0; i < n; i++)
   		 {
        	if(stock[i] < L)
        		{
           			 contador++;
       			 }
   		 }

    return contador;
}

// Mi main de salida 	
int main()
{
    int n, stock[20], L, total, mayor, menor, alerta;
	
	cout << "ARREGLO UNIDIMENSIONAL (control de inventario)"<<endl; 

    cout << "_______    CONTROL DE INVENTARIO       _____" << endl;
    cout << endl;

    cout << "Ingrese la cantidad de productos del 1 al 20: ";
    cin >> n;

    while(n < 1 || n > 20)
    {
        cout << "Error de datos favor de ingresar una cantidad coherente: ";
        cin >> n;
    }

    inStock(stock, n);
    total=Total(stock, n);
    mayor=pMayor(stock, n);
    menor=pMenor(stock, n);

    cout << endl;
    cout << "Ingrese el limite de stock (minimo): ";
    cin >> L;

    while(L < 0)
    {
        cout << "No valido el limite tiene que ser igual o mayor a 0, ponga otro: ";
        cin >> L;
    }

    alerta = bajoStock(stock, n, L);

    cout << endl;
    cout << "----- DATOS FINALES DEL CONTROL DE INVENTARIO -----" << endl;
    cout << "Cantidad total de productos en existencia son: " << total << endl;
    cout << "Producto con mayor stock; Es el producto "<< mayor + 1 << ":"<< stock[mayor] << " unidades" << endl;
    cout << "Producto con menor stock; Es el Producto "<< menor + 1 << ":"<< stock[menor] << " unidades" << endl;
    cout << "Los productos por debajo del limite: |"<< L << "| son: "<< alerta << endl;

    if(alerta > 0)
    	{
        cout << "ALERTA se necesita revisar el reabastecimiento." << endl;
    	}
    else
    	{
        cout << "Sin problemas ya que no existe ni un producto debajo del limite" << endl;
   		 }
	
	cout << "FINALIZADO"<<endl; 
	
    return 0;
}


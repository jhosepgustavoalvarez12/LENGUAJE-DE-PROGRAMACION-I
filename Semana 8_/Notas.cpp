#include <iostream>
#include <string>
#include <fstream>
#include <cstdlib>   // atoi
#include <vector>    // lista de lineas
using namespace std;

// rellena con espacios para formar columnas
string columna(string texto, int ancho) 
{
	if ((int)texto.length() >= ancho)
		texto = texto.substr(0, ancho - 1);   // corta si es muy largo
	texto += " ";
	while ((int)texto.length() < ancho)
		texto += " ";
	return texto;
}

string titulos() 
{
	return columna("N", 4) + columna("Nombres", 20) + columna("A.paterno", 16)
	     + columna("A.materno", 12) + columna("Nota", 8) + "Edad";
}

// cuenta las lineas que ya tiene el archivo
int contarLineas() 
{
	ifstream entrada("notas.txt");
	string linea;
	int total = 0;
	while (getline(entrada, linea))
		total++;
	return total;
}

// pide los datos y guarda un registro en el archivo
void pedirRegistro(ofstream &archivo, int numero) 
{
	string nombre, paterno, materno, nota, edad;

	cout << "\nRegistro " << numero << endl;
	cout << "Nombres: ";          getline(cin, nombre);
	cout << "Apellido Paterno: "; getline(cin, paterno);
	cout << "Apellido Materno: "; getline(cin, materno);
	cout << "Nota: ";             getline(cin, nota);
	cout << "Edad: ";             getline(cin, edad);

	archivo << columna(to_string(numero), 4) << columna(nombre, 20)
	        << columna(paterno, 16) << columna(materno, 12)
	        << columna(nota, 8) << edad << endl;
}

// opcion 1: crea el archivo desde cero
void escribir() 
{
	string texto;
	cout << "Se borraran los registros anteriores. Continuar? (s/n): ";
	getline(cin, texto);
	if (texto != "s" && texto != "S")
		return;

	cout << "Cuantos registros? ";
	getline(cin, texto);
	int n = atoi(texto.c_str());   // texto a numero
	if (n < 1) 
	{
		cout << "Cantidad no valida" << endl;
		return;
	}

	ofstream salida("notas.txt");
	if (!salida) 
	{
		cout << "No se pudo crear tu archivo bro" << endl;
		return;
	}

	salida << titulos() << endl;
	for (int i = 1; i <= n; i++)
		pedirRegistro(salida, i);

	salida.close();
	cout << "Registros guardados" << endl;
}

// opcion 2: muestra el archivo linea por linea
void leer() 
{
	ifstream entrada("notas.txt");
	if (!entrada) 
	{
		cout << "No se pudo leer el archivo. Primero escribe o agrega un registro" << endl;
		return;
	}

	string linea;
	int total = 0;
	cout << "\n===== LISTA DE REGISTROS =====" << endl;
	while (getline(entrada, linea))
	{
		cout << linea << endl;
		total++;
	}
	entrada.close();

	if (total > 0)
		total--;   // la primera linea son los titulos
	cout << "Total de registros: " << total << endl;
}

// opcion 3: agrega un registro al final
void agregar() 
{
	int lineas = contarLineas();

	ofstream archivo("notas.txt", ios::app);
	if (!archivo) 
	{
		cout << "No se pudo abrir el archivo" << endl;
		return;
	}

	if (lineas == 0)   // archivo nuevo: poner titulos
	{
		archivo << titulos() << endl;
		lineas = 1;
	}

	pedirRegistro(archivo, lineas);
	archivo.close();
	cout << "Registro agregado" << endl;
}

// copia todas las lineas del archivo a una lista
vector<string> cargar() 
{
	ifstream entrada("notas.txt");
	vector<string> lineas;
	string linea;
	while (getline(entrada, linea))
		lineas.push_back(linea);
	return lineas;
}

// vuelve a escribir el archivo con la lista
bool guardar(const vector<string> &lineas) 
{
	ofstream salida("notas.txt");
	if (!salida) 
	{
		cout << "No se pudo guardar el archivo" << endl;
		return false;
	}
	for (int i = 0; i < (int)lineas.size(); i++)
		salida << lineas[i] << endl;
	return true;
}

// muestra la tabla y pide el numero de registro (0 = ninguno)
int elegirRegistro(const vector<string> &lineas) 
{
	if (lineas.size() < 2) 
	{
		cout << "No hay registros" << endl;
		return 0;
	}

	leer();
	string texto;
	cout << "Numero de registro (0 para cancelar): ";
	getline(cin, texto);
	int num = atoi(texto.c_str());

	if (num < 0 || num >= (int)lineas.size()) 
	{
		cout << "Ese registro no existe" << endl;
		return 0;
	}
	return num;
}

// opcion 4: cambia un solo dato de un registro
void modificar() 
{
	vector<string> lineas = cargar();
	int num = elegirRegistro(lineas);
	if (num == 0)
		return;

	cout << "\nQue dato quieres cambiar?" << endl;
	cout << "1. Nombres" << endl;
	cout << "2. Apellido Paterno" << endl;
	cout << "3. Apellido Materno" << endl;
	cout << "4. Nota" << endl;
	cout << "5. Edad" << endl;
	cout << "Opcion: ";

	string campo;
	getline(cin, campo);

	// donde empieza cada columna y cuanto mide
	int inicio, ancho;
	if (campo == "1")      { inicio = 4;  ancho = 20; }
	else if (campo == "2") { inicio = 24; ancho = 16; }
	else if (campo == "3") { inicio = 40; ancho = 12; }
	else if (campo == "4") { inicio = 52; ancho = 8;  }
	else if (campo == "5") { inicio = 60; ancho = 0;  }
	else 
	{
		cout << "Opcion no valida" << endl;
		return;
	}

	string nuevo;
	cout << "Nuevo valor: ";
	getline(cin, nuevo);

	string &linea = lineas[num];
	while (linea.length() < 60)   // por si la linea es corta
		linea += " ";

	if (campo == "5")
		linea.replace(inicio, string::npos, nuevo);   // la edad va al final
	else
		linea.replace(inicio, ancho, columna(nuevo, ancho));

	if (guardar(lineas))
		cout << "Registro modificado" << endl;
}

// opcion 5: borra un registro completo
void borrar() 
{
	vector<string> lineas = cargar();
	int num = elegirRegistro(lineas);
	if (num == 0)
		return;

	string texto;
	cout << "Seguro que quieres borrar el " << num << "? (s/n): ";
	getline(cin, texto);
	if (texto != "s" && texto != "S")
		return;

	lineas.erase(lineas.begin() + num);

	// vuelve a numerar los que quedan
	for (int i = 1; i < (int)lineas.size(); i++)
		lineas[i].replace(0, 4, columna(to_string(i), 4));

	if (guardar(lineas))
		cout << "Registro borrado" << endl;
}

int main() 
{
	string opcion;

	do 
	{
		cout << "\n===== MENU =====" << endl;
		cout << "1. Escribir (archivo nuevo)" << endl;
		cout << "2. Leer registros" << endl;
		cout << "3. Agregar registro" << endl;
		cout << "4. Modificar registro" << endl;
		cout << "5. Borrar registro" << endl;
		cout << "6. Salir" << endl;
		cout << "Opcion: ";

		if (!getline(cin, opcion))
			break;

		if (opcion == "1")      escribir();
		else if (opcion == "2") leer();
		else if (opcion == "3") agregar();
		else if (opcion == "4") modificar();
		else if (opcion == "5") borrar();
		else if (opcion != "6") cout << "Opcion no valida" << endl;

	} while (opcion != "6");

	cout << "Programa terminado. Hasta luego!" << endl;
	return 0;
}
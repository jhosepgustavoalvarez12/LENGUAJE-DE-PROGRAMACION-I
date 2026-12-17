// ============================================================
// RECURSIÓN MÚLTIPLE EN C++  -  función esc(n)
//
//   esc(1) = 1                      (caso base)
//   esc(2) = 2                      (caso base)
//   esc(n) = esc(n-1) + esc(n-2)    (2 llamadas recursivas)
//
// La salida muestra el árbol de llamadas, igual que en la pizarra.
// ============================================================
#include <iostream>
#include <string>
#include <vector>
using namespace std;

vector<string> lineas;      // líneas del árbol (se completan al retornar)
int totalLlamadas = 0;      // contador de llamadas

// prefijo: sangría acumulada | ultimo: ¿es el hijo derecho? | raiz: ¿es esc(n) inicial?
int esc(int n, string prefijo = "", bool ultimo = true, bool raiz = true) {
    totalLlamadas++;
    int pos = lineas.size();
    lineas.push_back("");                       // reserva la línea de este nodo

    string conector = raiz ? "" : (ultimo ? "`-- " : "|-- ");
    string prefijoHijos = prefijo + (raiz ? "" : (ultimo ? "    " : "|   "));

    int resultado;
    string nota = "";

    if (n == 1) {                               // caso base 1
        resultado = 1;
        nota = "   <- caso base";
    } else if (n == 2) {                        // caso base 2
        resultado = 2;
        nota = "   <- caso base";
    } else {                                    // recursión múltiple
        int a = esc(n - 1, prefijoHijos, false, false);   // 1ª llamada
        int b = esc(n - 2, prefijoHijos, true,  false);   // 2ª llamada
        resultado = a + b;
        nota = "   (" + to_string(a) + " + " + to_string(b) + ")";
    }

    lineas[pos] = prefijo + conector + "esc(" + to_string(n) + ") = "
                + to_string(resultado) + nota;
    return resultado;
}

int main() {
    int n;
    cout << "Cuando n = ";
    cin >> n;

    if (n < 1) {
        cout << "n debe ser mayor o igual a 1" << endl;
        return 0;
    }

    int r = esc(n);

    cout << "\n=== ARBOL DE LLAMADAS ===\n" << endl;
    for (const string& l : lineas) cout << l << endl;

    cout << "\nResultado: " << r << endl;
    cout << "Total de llamadas: " << totalLlamadas << endl;
    return 0;
}
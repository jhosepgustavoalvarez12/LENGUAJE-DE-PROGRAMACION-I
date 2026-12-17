#include <iostream>
#include <vector>

using namespace std;

void selectionSort(vector<int>& arr);

void selectionSort(vector<int>& arr)
{
	int n = arr.size();

	for (int i = 0; i < n - 1; i++)
	{
		int minIndex = i;

		for (int j = i + 1; j < n; j++)
		{
			if (arr[j] < arr[minIndex])
			{
				minIndex = j;
			}
		}

		if (minIndex != i)
		{
			int aux = arr[i];
			arr[i] = arr[minIndex];
			arr[minIndex] = aux;
		}
	}
}

int main()
{
	int n;                                   

	cout << "Diga la cantidad de numeros que desea ordenar:  ";
	cin >> n;

	vector<int> numeros(n);  

	for (int i = 0; i < n; i++)
	{
		cout << "Numero " << i + 1 << ": ";
		cin >> numeros[i];    
	}
	
	cout << "Lista Original: ";

	for (int num : numeros)
	{
		cout << num << " ";
	}
	cout << endl;

	selectionSort(numeros);

	cout << "Lista Ordenada: ";

	for (int num : numeros)
	{
		cout << num << " ";
	}
	cout << endl;

	return 0;
}



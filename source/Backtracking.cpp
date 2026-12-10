#include "Backtracking.h"
#include <iostream>
#include <cmath>
#include <chrono>

using namespace std;

// std::vector<int> encontrarSeamBacktracking(const std::vector<std::vector<double>>& energia) {
//     return {};
// }

//funcion auxiliar recursiva para poder llamar a mas parametros y hacer la recursion
//el funcionamiento del algoritmo es el mismo que el de fuerza bruta, agregandole la poda
void encontrarSeamBacktrackingAux (const vector<vector<double>>& energia, vector<int> act, vector<int>& res, int i, double costo_actual, double& costo_res){
//Parametros llamados: energia=matriz original; act= camino actual; res= mejor camino encontrado; i=iterar sobre las filas de la matriz; costo_actual= costo del camino actual; costo_res=costo del mejor camino encontrado
    if (i>= energia.size()){
        if(costo_actual < costo_res){
            res=act;
            costo_res = costo_actual;
        }
        return;
    }
    else{
        if(act.size()==0){
            for(int j=0; j<energia[0].size(); j++){ 
                act.push_back(j);
                costo_actual= energia[0][j];
                encontrarSeamBacktrackingAux(energia, act, res, i+1, costo_actual, costo_res);
                costo_actual= 0;
                act.pop_back();
            }
        } else {
            if(costo_actual < costo_res){ //poda: chequeo si el costo actual es mejor que el costo que tengo guardado como "mejor camino"
                int j = act[act.size()-1]; 
                if( j-1 >=0){
                    act.push_back(j-1);
                    costo_actual = costo_actual + energia[i][j-1];
                    encontrarSeamBacktrackingAux(energia, act,res, i+1, costo_actual, costo_res);
                    costo_actual = costo_actual - energia[i][j-1];
                    act.pop_back();
                }

                if( j+1< energia[0].size()){
                    act.push_back(j+1);
                    costo_actual = costo_actual + energia[i][j+1];
                    encontrarSeamBacktrackingAux(energia, act,res, i+1, costo_actual, costo_res);
                    costo_actual = costo_actual - energia[i][j+1];
                    act.pop_back();
                }
                
                act.push_back(j);
                costo_actual = costo_actual + energia[i][j];
                encontrarSeamBacktrackingAux(energia, act, res, i+1, costo_actual, costo_res);
                costo_actual = costo_actual - energia[i][j];
                act.pop_back();
            }
        }
        return;
    }
}


//funcion principal que llama a la auxiliar para realizar el algoritmo de fuerza bruta
vector<int> encontrarSeamBacktracking(const vector<vector<double>>& energia) {
    vector<int> res; 
    vector <int> act;
    double costo_minimo = INFINITY;

    auto inicio = chrono::high_resolution_clock::now();
    encontrarSeamBacktrackingAux(energia, act, res, 0, 0, costo_minimo);
    auto fin = chrono::high_resolution_clock::now();

    chrono::duration<double> duracion = fin - inicio;

    cout << "Backtracking tardo " << duracion.count() << " segundos en correr." << endl;
    return res;
}
#include "FuerzaBruta.h"
#include <iostream>
#include <cmath>
#include <chrono>

using namespace std;

//funcion auxiliar recursiva para poder llamar a mas parametros y hacer la recursion
void encontrarSeamFuerzaBrutaAux(const vector<vector<double>>& energia, vector<int> act, vector<int>& res, int i, double costo_actual, double &costo_res){
//Parametros llamados: energia=matriz original; act= camino actual; res= mejor camino encontrado; i=iterar sobre las filas de la matriz; costo_actual= costo del camino actual; costo_res=costo del mejor camino encontrado
    //Caso base: si me pase de la ultima fila de la matriz
    if (i>= energia.size()){  
        if(costo_actual < costo_res){
            res=act;  //res= camino con minima energía encontrado
            costo_res = costo_actual; //costo_res= costo total del camino con minima energía encontrado
        }
        return;
    }
    //Caso recursivo
    else{
        if(act.size()==0){ //si todavia no recorri nada
            for(int j=0; j<energia[0].size(); j++){ //itero en las columnas de la primera fila
                act.push_back(j);
                costo_actual = energia[0][j];
                encontrarSeamFuerzaBrutaAux(energia, act, res, i+1, costo_actual, costo_res);
                costo_actual = 0;
                act.pop_back();
            }
        } else {//con este ciclo recorro la primer fila

            int j = act[act.size()-1]; // entro a la ultima posición de act
            if( j-1 >=0){ //me muevo hacia abajo a la izquierda
                act.push_back(j-1); //agrego el elemento a act para ver si esta incluido en mi camino minimo o no
                costo_actual = costo_actual + energia[i][j-1];
                encontrarSeamFuerzaBrutaAux(energia, act,res, i+1, costo_actual, costo_res);
                costo_actual = costo_actual - energia[i][j-1];
                act.pop_back();
            }

            if( j+1< energia[0].size()){ //me muevo hacia abajo a la derecha
                act.push_back(j+1);
                costo_actual = costo_actual + energia[i][j+1];
                encontrarSeamFuerzaBrutaAux(energia, act,res, i+1, costo_actual, costo_res);
                costo_actual = costo_actual - energia[i][j+1];
                act.pop_back();
            }
             //me muevo hacia abajo
            act.push_back(j);
            costo_actual = costo_actual + energia[i][j];
            encontrarSeamFuerzaBrutaAux(energia, act, res, i+1, costo_actual, costo_res);
            costo_actual = costo_actual - energia[i][j];
            act.pop_back();
        }
        return;
    }
}


//funcion principal que llama a la auxiliar para realizar el algoritmo de fuerza bruta
vector<int> encontrarSeamFuerzaBruta(const vector<vector<double>>& energia) {
    vector<int> res; //res va a contener el mejor camino
    vector <int> act; //act va a contener mi camino actual
    double costo_minimo = INFINITY; //iniciado en infinito para que en el segundo if del caso base, en la primera iteracion entre si o si

    auto inicio = chrono::high_resolution_clock::now();
    encontrarSeamFuerzaBrutaAux(energia, act, res, 0, 0, costo_minimo);
    auto fin = chrono::high_resolution_clock::now();

    chrono::duration<double> duracion = fin - inicio;

    cout << "Fuerza Bruta tardo " << duracion.count() << " segundos en correr." << endl;
    return res;
}
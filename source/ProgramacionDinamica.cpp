#include "ProgramacionDinamica.h"
#include "FuerzaBruta.h"
#include <iostream>
#include <cmath>
#include <chrono>

using namespace std;

vector<int> encontrarSeamPD(const vector<vector<double>>& energia) {
    auto inicio = chrono::high_resolution_clock::now();
    int n = energia.size(); //n=cantidad de filas
    int m = energia[0].size(); //m=cantidad de columnas

    vector<vector<double>> memo(n, vector<double>(m, 0.0)); //me creo la matriz para ir guardando el camino minimo

    for(int j=0; j<m; j++){
        memo[0][j] = energia[0][j]; //me guardo en memo la primera fila original
    }

    //Recorro energía y voy guardando los costos minimos
    for(int i = 1; i<n; i++){ //recorro las filas desde la segunda hasta la fila final
        for(int j = 0; j<m; j++){ //recorro columna de mi fila i
            if(j-1>=0 && j+1<energia[0].size()){ //si puedo moverme a cualquier posicion(abajo, abajo izquierda, abajo derecha)para seguir mi camino
                memo[i][j] = energia[i][j] + min(min(memo[i-1][j-1], memo[i-1][j]), memo[i-1][j+1]); //me guardo en memo el minimo entre las 3 opciones
            } else if(j-1<0 && j+1>= energia[0].size()){ // si mi matriz es de una sola columna no me puedo mover ni abajo a la izquierda ni abajo a la derecha
                memo[i][j] = energia[i][j] + memo[i-1][j];
            } else if(j-1<0){ //si estoy en un borde izquierdo y no me puedo mover abajo a la izquierda
                memo[i][j] = energia[i][j] + min(memo[i-1][j], memo[i-1][j+1]);
            } else { //si estoy en un borde derecho y no me puedo mover abajo a la derecha
                memo[i][j] = energia[i][j] + min(memo[i-1][j], memo[i-1][j-1]);
            }
        }
    }

    //Busco el costo minimo de la ultima fila de memo
    int posicion_minima= 0;
    for(int j=0; j<m; j++){
        if(memo[n-1][j] <= memo[n-1][posicion_minima]){
            posicion_minima = j; //posicion minima= posicion donde esta el costo minimo
        }
    }

    //Reconstruyo la solución (el camino minimo)
    vector<int> res = {posicion_minima}; //empiezo desde la posicion en donde encontre el mejor camino
    for(int i=n-1; i>0; i--){ //recorro la matriz de abajo a arriba
        vector<int> aux = {posicion_minima}; //me guardo la posicion donde esta el costo minimo
        if(posicion_minima-1>=0 && memo[i-1][posicion_minima-1] < memo[i-1][posicion_minima]){ //si la posicion de la izquiera tiene menor costo
            aux = {posicion_minima-1};
        }
        if(posicion_minima+1< energia[0].size() && memo[i-1][aux[0]] > memo[i-1][posicion_minima +1]){ //si la posicion de la derecha tiene menor costo
            aux = {posicion_minima +1};
        }
        posicion_minima = aux[0]; // me guardo la posicion del costo minimo de la fila de arriba
        aux.insert(aux.end(), res.begin(), res.end()); //inserto la posicion con el costo minimo al inicio de auz
        res = aux;
    }

    auto fin = chrono::high_resolution_clock::now();
    chrono::duration<double> duracion = fin - inicio;
    cout << "Programación dinmámica tardo " << duracion.count() << " segundos en correr." << endl;
    return res;
}
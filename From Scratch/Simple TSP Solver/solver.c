#include <stdio.h>
#include <time.h>
#include <stdlib.h>

#define random(a, b) (a + (rand()%(b-a)))


int main(int argc, char *argv[]){
	
	unsigned int nPoblacion;
	double pMutacion;
	unsigned int seed;
	
	switch(argc){
		case 3:
			nPoblacion = atoi(argv[1]);
			pMutacion = atof(argv[2]);
			seed = time(NULL);
			break;
		case 4:
			nPoblacion = atoi(argv[1]);
			pMutacion = atof(argv[2]);
			seed = atoi(argv[3]);
			break;
		default:
			printf("Uso: ./solver [req:nPoblacion] [req:pMutacion] [opc:seed]\n");
			return 1;
			break;
	}
	
	printf("semilla: %u\n", seed);
	srand(seed);
	
	
	//Leer parámetros
	unsigned int nNodos;
	unsigned char* dist;
	
	FILE* entrada = fopen("data.txt", "r");
	if(entrada == NULL){
		perror("fopen");
		return 1;
	}
	
	printf("Parámetros:\n");
	fscanf(entrada, "%u", &nNodos);
	printf("nNodos = %u\n", nNodos);
	dist = malloc(nNodos*nNodos*sizeof(unsigned char));
	for(int i=0;i<nNodos;i++){
		for(int j=0;j<nNodos;j++){
			fscanf(entrada, "%hhu", &(dist[i*nNodos + j]));
			printf("%03hhu ", dist[i*nNodos + j]);
		}
		printf("\n");
	}
	printf("\n");
	
	
	//Generar población inicial
	unsigned char** rutas = malloc(nPoblacion*sizeof(unsigned char*));
	unsigned int* fitness = calloc(nPoblacion, sizeof(unsigned int));
	printf("Población inicial:\n");
	for(size_t i=0;i<nPoblacion;i++){
		//Permutacion aleatoria
		rutas[i] = malloc((nNodos + 1)*sizeof(unsigned char));
		for(size_t j=0;j<nNodos;j++) rutas[i][j] = j;
		rutas[i][nNodos] = 0;
		for(size_t j=1;j<nNodos;j++){
			size_t k = random(j, nNodos);
			unsigned char temp = rutas[i][j];
			rutas[i][j] = rutas[i][k];
			rutas[i][k] = temp;
		}
	}
	printf("\n");
	
	//Evaluar
	for(size_t j=0;j<nNodos-1;j++){
		fitness[i] += dist[rutas[i][j]*nNodos + rutas[i][j+1]];
	}
		
	//Mostrar soluciones iniciales
	printf("\t");
	for(size_t j=0;j<nNodos+1;j++){
		printf("%d ", (unsigned int)rutas[i][j]);
	}
	printf("-> %d\n", fitness[i]);
	
	
	unsigned int it = 100;
	
	
	while(it>0){
		//Seleccionar padres
		
		
		it--;
	}
	
	
	
	
	
	return 0;
}
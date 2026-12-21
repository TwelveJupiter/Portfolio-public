#include <stdio.h>
#include <time.h>
#include <stdlib.h>


int main(int argc, char *argv[]){
	
	unsigned int n;
	unsigned int seed;
	
	switch(argc){
		case 2:
			seed = (unsigned int)time(NULL);
			break;
		case 3:
			seed = (unsigned int)atoi(argv[2]);
			break;
		default:
			printf("Uso: ./solver [req:n] [opc:seed]\n");
			return 1;
			break;
	}
	
	n = atoi(argv[1]);
	srand(seed);
	
	
	unsigned char* dist = malloc(n*n*sizeof(unsigned char));
	for(int i=0;i<n;i++){
		for(int j=i;j<n;j++){
			if(i == j) {
				dist[i*n + j] = 0;
			} else {
				dist[i*n + j] = rand()&0xFF;
				dist[j*n + i] = dist[i*n + j];
			}
		}
	}
	
	
	FILE* salida = fopen("data.txt", "w");
	fprintf(salida, "%d\n", n);
	for(int i=0;i<n;i++){
		for(int j=0;j<n;j++){
			fprintf(salida, "%d ", dist[i*n + j]);
		}
		fprintf(salida, "\n");
	}
	fclose(salida);
	
	
	return 0;
}
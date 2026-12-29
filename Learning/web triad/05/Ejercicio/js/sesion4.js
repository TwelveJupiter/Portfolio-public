// a)
const limite = 1000;
let suma = 0;
for(let i = 1;i < limite;i++){
    if(i%3===0 || i%5===0) {
        suma += i;
    }
}
console.log(suma);

// b)
let capital = 0;
const aporte = 0;
const tasa = 0.01;
const meta = 200000;
let meses = 0;

let alcanzable = true;
while(capital < meta){
    const inicial = capital;
    capital *= (1 + tasa);
    capital += aporte;
    meses++;
    if(capital <= inicial){
        console.log("Nunca llegas a la meta");
        alcanzable = false;
        break;
    }
}
if(alcanzable) console.log(`${meses} meses`);




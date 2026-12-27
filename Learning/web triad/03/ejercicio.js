const edad = 90;
console.log(18 < edad < 65);      //Devuelve true, porque 18 < 90 = true, y true=1<65

let x = 0;
if (x = 5) console.log("entré");  // Imprime el mensaje, ya que una asignación retorna verdadero

const stock = 0;
if (stock) console.log("hay dato"); else console.log("no hay dato"); // 0 es falsy, imprime "no hay dato"

// ORIGINAL
/*
// Valores que llegan desde dos <input>: siempre son strings
const productos = "3";
const envio = "2000";
const precioUnitario = 1500;

const subtotal = productos * precioUnitario;
const total = subtotal + envio;
console.log(total);
*/

// CORREGIDO
// Valores que llegan desde dos <input>: siempre son strings
const productos = "3";
const envio = "2000";
const precioUnitario = 1500;

const subtotal = Number(productos) * precioUnitario;
const total = subtotal + Number(envio);
console.log(total);


//Variables iniciales
let edad = 0;
let esEstudiante = false;
let dia = "lunes";

//Validar edad
let edadValida = true;
if(Number.isNaN(edad) || typeof(edad) !== typeof(0) || edad < 0) edadValida = false;


let precio = -1;
if(edadValida){
    if(edad < 6) precio = 0;
    else if(edad <= 17) precio = 2000;
    else if(edad <= 64) esEstudiante ? precio = 3000 : precio = 4000;
    else precio = 1500;

    if(dia === "miércoles") precio /= 2;

    precio === 0 ? console.log(`Gratis`) : console.log(`El precio es ${precio}`);
} else {
    console.log(`Edad inválida`);
}




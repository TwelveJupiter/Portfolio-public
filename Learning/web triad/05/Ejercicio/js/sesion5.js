function mesesParaMeta(capital, aporte, tasa, meta){
    let meses = 0;
    let alcanzable = true;
    while(capital < meta){
        const inicial = capital;
        capital *= (1 + tasa);
        capital += aporte;
        meses++;
        if(capital <= inicial){
            return null;
        }
    }
    if(alcanzable) return meses;
}
console.log(mesesParaMeta(100000, 20000, 0.01, 200000));
console.log(mesesParaMeta(200000, 20000, 0.01, 200000));
console.log(mesesParaMeta(100000, 0, 0, 200000));

function max(a, b){
    return a>b ? a: b;
}

function anchoTotal(ancho, padding, borde, boxSizing = "content-box"){
    if(boxSizing === "content-box"){
        return ancho + 2*borde + 2*padding;
    } else if (boxSizing === "border-box"){
        return max(2*borde + 2*padding, ancho);
    } else {
        return null;
    }
}

console.log(anchoTotal(300, 20, 5));
console.log(anchoTotal(300, 20, 5, "border-box"));
console.log(anchoTotal(30, 20, 5, "border-box"));

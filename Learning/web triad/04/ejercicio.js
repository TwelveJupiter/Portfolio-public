let t = "0";
for (let i = 1; i <= 3; i++) t += i;
console.log(t);                      // "0123"

let n = 10;
while (n > 0) n -= 3;
console.log(n);                      // -2

for (let i = 1; i <= 5; i++) {
  if (i === 2) continue;
  if (i === 4) break;
  console.log(i);                    // 1 3
}




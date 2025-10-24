
/*
function sum(a, b){
    return a + b;
}

console.log(sum(2,3));


let sum = function (a, b){
    return a + b;
}

console.log(sum(5,6));

let x = (function(a, b){
    return a + b;
})(6, 8);

console.log(x);


let sum = new Function(
    'a',
    'b',
    'return a + b'
);

console.log(sum(9, 5));

let sum = (a, b) => { return a + b;}
console.log(sum(7,6));

*/

let sum = (a, b) => a + b;
console.log(sum(7, 6));

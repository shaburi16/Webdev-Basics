/*JavaScript supports two types of conversion:
1. Explicit Conversion : When a developer manually converts one data type into another using built-in JavaScript methods.
2. Implicit Conversion : When JavaScript automatically converts one data type into another during an operation. */


let score = "55sha"
console.log(typeof score)           //string
console.log(typeof (score));        //string

let valueInNumber = Number(score)
console.log(typeof valueInNumber); //number
console.log(valueInNumber);        //NaN

//NULL
let sale = null
console.log(typeof sale);         //object
console.log(sale);                //null
console.log(Number(sale));        //0

//UNDEFINED
let num = undefined
console.log(typeof num);         //undefined
console.log(num);                //undefined
console.log(Number(num));        //NaN


// "55" => 55
// "55sha" => NaN
// true => 1
// false => 0

//BOOLEAN
console.log(Boolean(score));     //true
console.log(Boolean(sale));      //false

// 1 => true
// 0 => false
// "" => false
// "hii" => true 

//String
let someNumber = 33
let stringNumber = String(someNumber)
console.log(stringNumber);       //33
console.log(typeof stringNumber);//string




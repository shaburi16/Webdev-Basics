// 1. Arithmetic Operations

let a = 10;
let b = 3;
console.log(a + b);  // 13
console.log(a - b);  // 7
console.log(a * b);  // 30
console.log(a / b);  // 3.333...
console.log(a % b);  // 1
console.log(a ** b); // 1000

let x = 5
console.log(x++); // 5 (Post-increment)
console.log(x);   // 6

let y = 5;
console.log(++y); // 6 (Pre-increment)

/* - x++ → Use first, then increase.
   - ++x → Increase first, then use  */

//------------------------------------------------------------------------------------------------

// 2. Assignment Operations

let sum = 10;

sum += 5;
console.log(sum); // 15

sum -= 3;
console.log(sum); // 12

sum *= 2;
console.log(sum); // 24

sum /= 4;
console.log(sum); // 6

//--------------------------------------------------------------------------------

// 3. Comparison Operations

console.log(5 == "5");  // true
console.log(5 === "5"); // false

/*
   ==	   Equal (loose)	   5 == "5"	   true
   ===	Strict equal	   5 === "5"	false
   !=	   Not equal	      5 != 3	   true
   !==	Strict not equal	5 !== "5"	true
   >	   Greater than	   10 > 5	   true
   <	   Less than	      10 < 5	   false
   >=	   Greater or equal	10 >= 10	   true
   <=	   Less or equal     5 <= 10	   true

   - == checks value after possible type conversion.
   - === checks both value and data type.
*/

//------------------------------------------------------------------------------------------

// 4. Logical Operations

let age = 23;
let hasID = true;

console.log(age >= 18 && hasID); // true
console.log(age >= 18 || hasID); // true
console.log(!hasID);             // false

/*
   &&     AND   Both conditions must be True 
   ||     OR    At least one condition must be true 
   !      NOT   Reverses the result 
*/
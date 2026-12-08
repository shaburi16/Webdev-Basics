/*  -String	= "Hello";	Text
    -Number =	25, 10.5; Numbers
    -Boolean = true, false	
    Undefined =	let x;	Value not assigned
    Null = let x = null;	Intentionally empty */
 
    // 1. String
let name = "Shaburi";

// 2. Number
let age = 23;

// 3. Boolean
let isStudent = true;

// 4. Undefined
let x;

// 5. Null
let salary = null;


// 8. Object
let student = {
    name: "Shaburi",
    age: 23
};

// 9. Array
let fruits = ["Apple", "Mango", "Orange"];

// 10. Function
function greet() {
    console.log("Hello Shaburi!");
}

// Checking data types
console.table([name,age,isStudent,x,salary,student,fruits,greet]);      // string

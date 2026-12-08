// - Use const by default.
// - Use let when the value needs to change.
// - Avoid var in modern JavaScript.- 

// - var → Function scoped.
// - let → Block scoped { }.
// - const → Block scoped { }.

// - let and const cannot be used before declaration.
// - const must be initialized when declared.

const accountId = 15
let accountEmail = "ram@google.com"
var accountPassward = "1234"
accoundCity = "Mumbai"

let somthing; 
// - let something; → Declared, but no value assigned.
// - something = 10; → Assign a value later.

// accountId = 20 not allowed cause its const and it cant be change
accountEmail = "rani@googlr.com"
accountPassward = "5678"
accoundCity = "Goa"
somthing = "cake"

console.log(accountId);

console.table([accountEmail,accountId,accountPassward,accoundCity,somthing])

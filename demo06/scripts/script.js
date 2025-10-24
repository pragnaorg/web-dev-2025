function appendToDisplay(value) {
    document.getElementById('display').value += value;
}

function clearDisplay() {
    document.getElementById('display').value = '';
}

function calculate() {
    const display = document.getElementById('display');
    try {
        display.value = eval(display.value); // Evaluates the mathematical expression
    } catch (error) {
        display.value = 'Error'; // Shows error if expression is invalid
    }
}

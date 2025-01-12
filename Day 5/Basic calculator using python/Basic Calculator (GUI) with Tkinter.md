**Basic Calculator (GUI) with Tkinter**


This is a basic calculator application built with Python and the Tkinter library. It supports basic arithmetic operations such as addition, subtraction, multiplication, and division, all within a clean and interactive GUI. The calculator features a sleek, black background, blue-colored operators, and white number buttons.

**Features**
Arithmetic Operations: Supports addition (+), subtraction (-), multiplication (*), and division (/).
Simple Interface: Clear and intuitive layout with buttons for numbers, operators, and a result display.
**Styling:**
Black background for the window.
White number buttons.
Blue-colored operators for better distinction.
Responsive button feedback (light gray background on click).
Clear Function: A "Clear" button (C) to reset the current input.
Error Handling: Displays an error message when invalid input or division by zero occurs.
Requirements:

Python: This application is built using Python 3.
Tkinter: Tkinter is the standard Python library for GUI development. It comes pre-installed with most Python installations.

**Installation**
Clone the repository (if you are using Git):

git clone https://github.com/Lordporus/calculator-tkinter.git
Install Tkinter: Tkinter should be installed by default with Python, but if it's missing, you can install it using the following:

**On Linux (Debian-based distributions):**

sudo apt-get install python3-tk
Run the script: To run the calculator, simply execute the Python script:

python3 calculator.py
**Usage**
Performing Calculations: Click on the number buttons to enter digits and the operator buttons (+, -, *, /) to perform the desired operation.
Result: Press the = button to evaluate the expression and display the result.
Clear: Press the C button to reset the current input.
Screenshot
Here is a preview of what the calculator looks like:

(Add your screenshot image in the "images" directory or remove this section if not applicable.)

**Code Explanation**
on_click(): Handles button clicks. If an operator or number is clicked, it appends to the expression. If = is pressed, the expression is evaluated using Python's eval() function.
Tkinter Widgets: We use Entry to display the result and Button to create all the calculator buttons. The buttons are arranged in a grid layout.
Styling: Custom styles are applied to make the interface visually appealing, with specific colors for operators and number buttons.
Contributing
If you would like to contribute to this project, feel free to fork the repository, make changes, and submit a pull request.

**License**
This project is licensed under the MIT License - see the LICENSE file for details.

**Contact**
For any inquiries or issues, feel free to contact:

E-mail: purushottam21028@gmail.com
GitHub: https://github.com/Lordporus
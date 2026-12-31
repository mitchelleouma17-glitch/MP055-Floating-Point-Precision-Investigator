MP055: Floating-Point Precision Investigator

1. About the Project

- This project looks at how Python handles numbers and floating-point precision.
It compares three number types: float, Decimal and Fraction.

- The program carries out three experiments: repeated addition, 
subtraction of close numbers and money calculations.
It also calculates absolute and relative errors and compares numbers using a tolerance.

2. Requirements

To run this program, you need:

- Python version 3.14.10
- Matplotlib library

3. Files Needed

Make sure the following files are in the same folder:

- MP055.py – contains the main program.
- MP055_test_data.csv – contains the input data used by the program.
- README.txt – contains the instructions for running the program.

4. How to Run the Program

1. Open Thonny.
2. Open the MP055.py file.
3. Check that MP055_test_data.csv is in the same folder.
4. Press F5 or click Run to run the program.
5. The results will be shown in the Thonny Shell.
6. The program will also create MP055_results.csv and display a graph of the floating-point error.

5. Output

After running the program, a file called MP055_results.csv is created.
It contains the results of the three experiments, including the reference values,
actual results, absolute errors and relative errors.

A graph is also displayed to show how the floating-point error changes when 0.1 is added 10,000 times.
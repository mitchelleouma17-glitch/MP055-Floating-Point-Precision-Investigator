import csv
import math
import matplotlib.pyplot as plt
from decimal import Decimal
from fractions import Fraction

def read_test_data():
    """Read experiment data from the csv file."""
    with open("MP055_test_data.csv","r") as file:
        reader=csv.reader(file)
        next(reader)
        rows=list(reader)
        valid_rows=[]
        
        for row in rows:
            if len(row) !=4:
               print("Invalid row: Expected 4 columns")
               continue
            
            if row[0] not in ["Repeated addition","Subtraction","Money calculation"]:
                print("Invalid experiment:",row[0])
                continue
            
            if row[0]=="Repeated addition":
                if row[1]=="" or row[3]=="":
                    print("Missing required values:",row[0])   
                    continue
            if row[0]=="Subtraction":
                if row[1]=="" or row[2]=="":
                    print("Missing required values:",row[0])
                    continue
            if row[0]=="Money calculation":
                if row[1]=="" or row[2]=="":
                    print("Missing required values:",row[0])
                    continue
            try:
                if row[0] == "Repeated addition":
                    float(row[1])
                    int(row[3])
                     
                    if int(row[3]) <= 0:
                       print("Invalid number of repetitions:", row)
                       continue

                elif row[0] == "Subtraction":
                    float(row[1])
                    float(row[2])

                elif row[0] == "Money calculation":
                    float(row[1])
                    float(row[2])

            except ValueError:
                print("Invalid numerical value:", row)
            
                continue
            
            valid_rows.append(row)
                
    return valid_rows

def repeated_addition(value,repetitions):
    """Add a value repeatedly and return the result"""
    float_total=0.0
    decimal_total=Decimal("0")
    fraction_total=Fraction(0)
    
    float_value=float(value)
    decimal_value=Decimal(str(value))
    fraction_value=Fraction(str(value))
    
    for i in range(repetitions):
        float_total += float_value
        decimal_total += decimal_value
        fraction_total += fraction_value
    
    return float_total,decimal_total,fraction_total

def subtraction_experiment(larger_number,smaller_number):
    """Subtract two close numbers and return the result."""
    float_result=float(larger_number)-float(smaller_number)
    
    decimal_result=Decimal(str(larger_number))-Decimal(str(smaller_number))
    
    fraction_result=Fraction(str(larger_number))-Fraction(str(smaller_number))
    
    return float_result,decimal_result,fraction_result

def money_calculation(amount1,amount2):
    """Add two money amounts using float,Decimal and Fraction"""
    float_result=float(amount1)+float(amount2)
    decimal_result=Decimal(str(amount1))+Decimal(str(amount2))
    fraction_result=Fraction(str(amount1))+Fraction(str(amount2))
    return float_result,decimal_result,fraction_result

def calculate_absolute_error(float_result,decimal_expected,
                             decimal_result,fraction_result):
    """Calculate absolute errors for float, Decimal and Fraction."""

    float_absolute_error=abs(Decimal.from_float(float_result)-decimal_expected)
    decimal_absolute_error=abs(decimal_result-decimal_expected)
    fraction_absolute_error=abs(fraction_result-Fraction(decimal_expected))

    return float_absolute_error,decimal_absolute_error,fraction_absolute_error

def calculate_relative_error(absolute_errors,decimal_expected):
    """Calculate relative errors for float, Decimal and Fraction."""
    
    float_relative_error=absolute_errors[0]/abs(decimal_expected)
    decimal_relative_error=absolute_errors[1]/abs(decimal_expected)
    fraction_relative_error=absolute_errors[2]/abs(Fraction(decimal_expected))

    return float_relative_error,decimal_relative_error,fraction_relative_error

def safe_compare(value1,value2,tolerance):
    """compare two values using a specified tolerance."""
    return math.isclose(value1,value2,rel_tol=tolerance,abs_tol=tolerance)

def main():
    """Run the experiments and display their results."""
    rows=read_test_data()
    
    with open("MP055_results.csv","w",newline="") as output_file:
        writer=csv.writer(output_file)
              
        for row in rows:
            
            if row[0]=="Repeated addition":
                actual_result=repeated_addition(row[1],int(row[3]))
                float_expected=float(row[1])*int(row[3])
                decimal_expected=Decimal(row[1])*int(row[3])
                fraction_expected=Fraction(row[1])*int(row[3])
                
            elif row[0]=="Subtraction":
                actual_result=subtraction_experiment(row[1],row[2])
                decimal_expected=Decimal(row[1])-Decimal(row[2])
                float_expected=float(decimal_expected)
                fraction_expected=Fraction(decimal_expected)
                
            elif row[0]=="Money calculation":
                actual_result=money_calculation(row[1],row[2])
                decimal_expected=Decimal(row[1])+Decimal(row[2])
                float_expected=float(decimal_expected)
                fraction_expected=Fraction(decimal_expected)
                
            absolute_errors=calculate_absolute_error(
                actual_result[0],decimal_expected,
                actual_result[1],actual_result[2])

            relative_errors=calculate_relative_error(
                absolute_errors,decimal_expected)
            
            writer.writerow([])
            writer.writerow(["Experiment:",row[0]])
            writer.writerow(["Reference value:",decimal_expected])
            writer.writerow([])
            writer.writerow(["Numeric type","Actual results","Absolute error","Relative error"])
            
            writer.writerow(["Float",actual_result[0], absolute_errors[0],relative_errors[0]])

            writer.writerow(["Decimal",actual_result[1],absolute_errors[1], relative_errors[1] ])
    
            writer.writerow([ "Fraction",actual_result[2],absolute_errors[2],relative_errors[2]])
            
            #Expected and actual results
            print("Experiment:", row[0])
            print()
            
            print("Expected result:")
            print("Float expected :",float_expected)
            print("Decimal expected :",decimal_expected)
            print("Fraction expected :",fraction_expected)
            
            print()
            
            print("Actual results:")
            print("Float result:", actual_result[0])
            print("Decimal result:", actual_result[1])
            print("Fraction result:", actual_result[2])
            
            print() #Adds a blank line
            
            # Absolute errors
            print(row[0],"Float absolute error:", absolute_errors[0])
            print(row[0],"Decimal absolute error:", absolute_errors[1])
            print(row[0],"Fraction absolute error:", absolute_errors[2])
            
            print() #Adds a blank line
            
            #Relative errors
            print(row[0],"Float relative error:", relative_errors[0])
            print(row[0],"Decimal relative error:", relative_errors[1])
            print(row[0],"Fraction relative error:", relative_errors[2])
            
            print()
                    
    # Hand-checked example
    print("Hand-checked example:")
    print("0.1 + 0.2=",0.1 + 0.2)
    print("Is 0.1 + 0.2 equal to 0.3?",0.1 + 0.2==0.3)
    print("safe comparison",
          safe_compare(0.1+0.2,0.3,1e-9))

def plot_accumulated_error():
    """Plot the accumulated floating-point error."""
    additions=[]
    errors=[]
    float_total=0.0
    reference_total=Decimal("0")
    
    for i in range(1,10001):
        float_total+=0.1
        additions.append(i)
        
        reference_total +=Decimal("0.1")
        float_as_decimal=Decimal.from_float(float_total)
        error=abs(float_as_decimal-reference_total)
        errors.append(float(error))
        
    plt.plot(additions, errors)
    plt.xlabel("Number of additions")
    plt.ylabel("Absolute floating-point error")
    plt.title("Accumulated Floating-Point Error")
    plt.grid(True)
    plt.show()     
    
if __name__=="__main__":
    main()
    plot_accumulated_error()
        
    
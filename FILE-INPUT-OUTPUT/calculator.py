#argparse-->built-in module
import argparse
#Create command-line argument parser
parser = argparse.ArgumentParser()
#add_argument()-->Define what arguments the user must provide.
parser.add_argument("num1",type=int)
parser.add_argument("num2",type=int)
#parse_args()-->Reads arguments from terminal.
args = parser.parse_args()
result= args.num1 + args.num2
print("Result:",result)



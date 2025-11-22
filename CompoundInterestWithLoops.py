# Program: Compound Interest with Loops
# Author: Jess DeMond
#
# --------------------------------------------

# Importing Professor C's Module - contains: inputFloatValidation, inputIntValidation, inputStringValidation
# Referenced script for Use inputPromptValidation

import inputPromptValidationModule

    #   ----------------------
    #   COMPOUNDING INTEREST
    #   ----------------------
    
def MonthlyInterest(fDeposit,fInterestRate):
  return fDeposit * fInterestRate

#   Main function asking for input(calling inputValidation and MonthlyInterest functions)
def main():
    
    #   ----------------------------------------------
    #   INPUT WITH VALIDATION - WITH CORRECT DATA TYPE:
    #   ----------------------------------------------

#   Deposit - numeric (float) and > 0, 0.01 minimum so 0 is not allowed
    fDeposit = inputPromptValidationModule.inputFloatValidation("What is the Original Deposit (positive value): ", 0.01)

#   Interest Rate - numeric (float) and > 0
    fInterestRate = inputPromptValidationModule.inputFloatValidation("What is the Interest Rate (positive value): ", 0.01)

#   Number of Months - numeric (integer) and > 0
    iMonths = inputPromptValidationModule.inputIntValidation("What is the Number of Months (positive value): ", 0)

#   Goal - numeric (float) and >= 0, Can be 0 but not negative, 0 = no goal
    fGoal = inputPromptValidationModule.inputFloatValidation("What is the Goal Amount (can enter 0 but not a negative): ", 0.0)


    #   ------------------------------------------------
    #   IMPORTED MODULE CONTAINS FOLLOWING REQUIREMENTS:
    #   ------------------------------------------------
    #   - If the contents are not numeric issue a message and prompt them again
    #       until the user enters a valid number for each of the input variables.
    #   - Make sure Deposit, Interest Rate Percentage and Number of Month are 
    #       non-zero and positive values or issue an error message and ask for input again.
    #   - The Goal amount can be 0 but not negative.
    #       If negative issue an error message and ask for input again.
    #   Note: Jess did not match the error messages with the requirements screenshot, but still the same function


    #   --------------
    #   MONTHLY RATE:
    #   --------------
    
    fMonthlyInterestRate = (fInterestRate/100)/12
    fAccountBalance = fDeposit

    #   ---------------------------------
    #   LOOP FOR MONTH AND TOTALS OUTPUT:
    #   ---------------------------------
    
    for iMonth in range(1, iMonths + 1):
      fAccountBalance += MonthlyInterest(fAccountBalance, fMonthlyInterestRate)
    
      print("Month: ", iMonth, "Account Balance is: $" + format(fAccountBalance, ",.2f"))

    #   -------------
    #   GOAL SETTING:
    #   -------------

    iMonth = 0
    fAccountBalance = fDeposit
    while fAccountBalance <= fGoal:
      fAccountBalance += MonthlyInterest(fAccountBalance, fMonthlyInterestRate)
      iMonth += 1
    
    print("It will take: ", iMonth, " months to reach the goal of $" + format(fGoal, ",.2f"))

#calling the main function
main()

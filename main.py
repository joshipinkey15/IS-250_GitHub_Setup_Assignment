# PSEUDOCODE
# Start
#     Ask user for exam1 score.
#     Ask user for exam2 score.
#     Ask user for exam3 score.
#
#     Process average = (exam1 + exam2 + exam3) / 3
#
#     If average >= 60
#         Print "You passed!"
#     ELSE
#         Print "You failed."
#     ENDIF
#
#     Print the average
# End

# Grade Calculator

# Ask the user for three exam scores
# Get the first score from the user
exam1 = float(input("Enter exam 1 score: "))
# Get the second score from the user
exam2 = float(input("Enter exam 2 score: "))
# Get the third score from the user
exam3 = float(input("Enter exam 3 score: "))

# Calculate the average
average = (exam1 + exam2 + exam3) / 3

# Check if the student passed or failed
if average >= 60:
    # If pass print
    print("You passed!")
else:
    # If fail print
    print("You failed.")  # failing condition

# Print the average score
print("Your average is:", average)

# Code complete


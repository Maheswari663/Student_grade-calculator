# Built-in & User-defined Functions Project

# User-defined function to calculate total
def calculate_total(m1, m2, m3):
    return m1 + m2 + m3

# Function to calculate average using default arguments
def calculate_average(total, subjects=3):
    return total / subjects

# Lambda function for grading
get_grade = lambda avg: (
    'A' if avg >= 90 else
    'B' if avg >= 80 else
    'C' if avg >= 70 else
    'D' if avg >= 60 else
    'F'
)

# Main function to take input and display results
def main():
    name = input("Enter Student Name: ")
    print("Enter marks for 3 subjects:")
    math = int(input("Math: "))
    science = int(input("Science: "))
    english = int(input("English: "))

    total = calculate_total(math, science, english)
    average = calculate_average(total)
    grade = get_grade(average)

    print("\n--- Result ---")
    print("Name:", name)
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)

# Call main function
main()

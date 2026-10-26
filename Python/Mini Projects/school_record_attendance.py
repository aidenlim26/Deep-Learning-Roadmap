#A school club records attendance for four meetings. Construct a Python program that
#   - uses a function named attendance_message(attended) with one input;
#   - returns "Excellent" when attended >=4, "Good" when attended >=2, otherwise "Improve";
#   - uses a counted loop to ask for four attendance values (1 for unattended, 0 for absent);
#   - keeps a running total of attendance and prints the message returned by the function after the loop.

def attendance_message(attended):
    if attended >=4:
        return "Excellent"
    elif attended >=2:
        return "Good"
    else:
        return "Improve"

running_total = []

for n in range(4):
    attendance_value = int(input("Enter attendance value: "))
    running_total.append(attendance_message(attendance_value))

print(running_total)

    
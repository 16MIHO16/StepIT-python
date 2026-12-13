
seconds = int(input("Enter the number of seconds: "))

hours = seconds // 3600
minutes = (seconds % 3600) // 60
final_seconds = seconds % 60

print(hours, "hours,", minutes, "minutes,", final_seconds, "seconds")

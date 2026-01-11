# MOOC programming 25 - part04-38_grade_statistics

#In this exercise you will write a program for printing out grade statistics for a university course.

#The program asks the user for results from different students on the course. These include exam points and numbers of exercises completed. The program then prints out statistics based on the results.

#Exam points are integers between 0 and 20. The number of exercises completed is an integer between 0 and 100.

#The program keeps asking for input until the user types in an empty line. You may assume all lines contain valid input, which means that there are two integers on each line, or the line is empty.

#When the user types in an empty line, the program prints out statistics. They are formulated as follows:

#The exercises completed are converted into exercise points, so that completing at least 10% of the exercises grants one point, 20% grants two points, and so forth. Completing all 100 exercises grants 10 exercise points. The number of exercise points granted is an integer value, rounded down.

#There is also an exam cutoff threshold. If a student received less than 10 points from the exam, they automatically fail the course, regardless of their total number of points.

# Write your solution here
# Get points and number of exercises from user and store values into lists.
def get_points_exercises():
    points_list = []
    exercises_list = []
    while True:
        user_input = input("Exam points and exercises completed: ")
        if user_input == "":
            break
        else:
            points, exercises = map(int, user_input.split())
            points_list.append(points)
            exercises_list.append(exercises)
    return points_list, exercises_list

#Get grade, based on points and exercises according to grading scale
def get_grade(points_list:list, exercises:list):
    grade_count = [0, 0, 0, 0, 0, 0]
    i = 0
    total_points = []
    while i < len(points_list):
        total_points.append(points_list[i] + int((exercises[i] / 10)))
        if points_list[i] < 10 or total_points[i] <= 14:
            grade_count[0] += 1
        elif 15 <= total_points[i] <= 17:
            grade_count[1] += 1
        elif 18 <= total_points[i] <= 20:
            grade_count[2] += 1
        elif 21 <= total_points[i] <= 23:
            grade_count[3] += 1
        elif 24 <= total_points[i] <= 27:
            grade_count[4] += 1
        elif 28 <= total_points[i] <= 30:
            grade_count[5] += 1
        i += 1
    return total_points, grade_count

# Display students grades statistisc
def statistics(grade_count:list, total_points:list):
    print("Statistics:")
    points_average = sum(total_points)/len(total_points)
    print(f"Points average: {points_average}")
    pass_percentage = round((sum(grade_count[1:]) / len(total_points))*100, 1)
    print(f"Pass percentage: {pass_percentage}")

    print("Grade distribution:")
    i = 5
    while i >= 0:
        print(f"{i}: " + grade_count[i] * "*")
        i -= 1

# Main function, call function above. Function by function incl. parameters.
def main():
    points_list, exercises_list = get_points_exercises()
    total_points, grade_count = get_grade(points_list, exercises_list)
    statistics(grade_count, total_points)

main()

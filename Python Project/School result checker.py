import time as t

Over_all_test_score = 30
Total_examination_score = 70
Total_student_Overall_score = 100


def main():
    x = int(input("\nStudent_first_test_score = "))
    z = int(input("Student_second_test_score = "))
    y = int(input("Student_examination_score = "))

    overall_test = x + z
    Total_student_overall_score = overall_test + y

    if overall_test > Over_all_test_score or y > Total_examination_score:
        print("Error in the info provided, check for errors.")
        t.sleep(1.5)
        main()

    print("\nYou scored {} out of {}".format(Total_student_overall_score, Total_student_Overall_score))
    t.sleep(2)

    if Total_student_overall_score <= 39:
        grade_mark = "Grade mark: F9"
        remark = "Very poor result need to work harder"

    elif Total_student_overall_score <= 44:
        grade_mark = "Grade mark: E8"
        remark = "Poor result need to work harder"

    elif Total_student_overall_score <= 49:
        grade_mark = "Grade mark: D7"
        remark = "Fair result need to work harder"

    elif Total_student_overall_score <= 54:
        grade_mark = "Grade mark: C6"
        remark = "Average result need to work harder"

    elif Total_student_overall_score <= 59:
        grade_mark = "Grade mark: C5"
        remark = "Average result need to work harder"

    elif Total_student_overall_score <= 64:
        grade_mark = "Grade mark: C4"
        remark = "Average result need to work harder"

    elif Total_student_overall_score <= 69:
        grade_mark = "Grade mark: B3"
        remark = "Very good result try to put in more effort :)"

    elif Total_student_overall_score <= 74:
        grade_mark = "Grade mark: B2"
        remark = "Very good result try to put in a little more effort"

    else:
        grade_mark = "Grade mark: A1"
        remark = "Excellent result"

    print(grade_mark)
    print(remark)

main()




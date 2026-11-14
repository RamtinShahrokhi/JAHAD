from testprojectmain import Student, Moadel, sorting_moadel, search_save

import time
class Panel:
    def show_panel(self):
        print("\n")
        print((35 * "*").center(175))
        print("SCHOOL PROJECT".center(176))
        print((35 * "*").center(175))
        print("\n")
        print("1- Student Panel")
        print("2- Teacher Panel")
        print("3- Exit")
        while True:
            try:
                number = int(input("Adad mored nazar ra vared konid >>  "))

                if number == 1:
                    print((35 * "*").center(175))
                    print("Student Panel".center(176))
                    print((35 * "*").center(175))
                    print("\n")
                    print("1- Voorood")
                    print("2- Exit")
                    while True:
                        try:
                            student_input = int(input("Adad mored nazar ra vared konid>> "))
                            if student_input == 1:
                                number_len = int(input("che tedad danesh amooz mikhahid vared konid>> "))
                                for i in range (number_len):
                                    name = input("name khod ra vared konid>> ")
                                    age = int (input ("age khod ra vared konid>> "))
                                    student = Student(name,age)
                                    student.take_exams()
                                    student.enter()
                                    student.sabt()
                                print(("Danesh amoozan sabt shodand").center(175))
                                time.sleep(2)
                                print("1- save va sort kardan")
                                print("2- Edit ")
                                print("3- Exit ")
                                time.sleep(1)
                                while True:
                                    try:
                                        second_student_input = int(input("Adad mored nazar ra vared konid>> "))
                                        if second_student_input == 1:
                                            student_moadel = Moadel(student)
                                            student_moadel.moadel()
                                            student_moadel.ghaboli()
                                            sorting = sorting_moadel(student)
                                            sorting.sorting()
                                            save = search_save()
                                            save.saving()
                                            print("Etelaat ba movafaghiat save shod")
                                            break


                                        elif second_student_input == 2:
                                            print("Ebteda baiad dade hara save konid")
                                        else:
                                            print("Shoma kharej shodid")
                                            time.sleep(0.5)
                                    except:
                                        print("Meghdar dorost vared konid")


                            elif student_input == 2:
                                time.sleep(1)
                                print("Shoma kharej shodid")
                                return


                        except:
                            time.sleep(1)
                            print("Dobare vared shavid")



                elif number == 2:
                    print("Felan dar dastrast nist")
                    return
                else:
                    return

            except:
                print("not found")


panel = Panel()

panel.show_panel()


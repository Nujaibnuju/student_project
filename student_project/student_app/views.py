from django.shortcuts import render, redirect
from django.contrib.auth import authenticate,login
from .models import User, MentorSubject,Student,Department





""" Admin """
""" user name = nuju """
""" password = 1234 """
""" email = nujaibnuju441@gmail.com """


#Teacher Home Page


def get_register(request):

    msg = ""

    sucsess = ""

    if request.method == 'POST':

        username = request.POST.get('username')
        email    = request.POST.get('email')
        password = request.POST.get('password')
        role     = request.POST.get('role')

        if User.objects.filter(email=email).exists():

            msg = "email Already Exists...."


        else:

            user = User.objects.create_user(

                username = username,
                email    = email,
                password = password,
                role     = role,
            )  


            sucsess = "registration Succsess fuly"



    return render(request,'register.html',{
        'msg':msg,
        'sucsess':sucsess,

        })



def get_login(request):

    Succsess = ""
    fail  = ""

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')


        user = authenticate(request, username=username, password=password)

        print("User",user)



        if user is not None:


            login(request, user)

            if user.role == 'mentor':

                return redirect('mentor_dashboard')


            elif user.role == 'student':


                return redirect('student_dashbaord')

            Succsess = "Login Succsess fully"

        else:


            fail = "Username & password Invalid.."



    return render(request,'login.html',{
        'Succsess':Succsess,
        'fail':fail,
    })

#ramesh 1234
def mentor_dashboard(request):

    student_count = User.objects.filter(role='student').count()

    return render(request,'mentor_dashboard.html',{'student_count':student_count})


#shanu 123
def student_dashbaord(request):


    return render(request,'student_dashboard.html')




def login_student(request):

    student_login = User.objects.filter(role='student')


    return render(request,'login_student.html',{'student_login':student_login})



def my_subjects(request):
   

    mysubject  = MentorSubject.objects.filter(
        mentor = request.user
    )
    print(mysubject)
  

    return render(request, 'my_subject.html', {
        'mysubject': mysubject
    })


def mentor_profile(request):

    if request.method == 'POST':

        place  = request.POST.get('place')
        age    = request.POST.get('age')
        gender = request.POST.get('gender')
        image  = request.FILE.get('image')
        join   = request.POST.get('joindate')


        ProfileMentor.objects.create(
            place = place,
            age   = age,
            gender = gender,
            img    = image,
            join_date = join,
        )



    return render(request,'mentor_profile.html')



def index(request):


    return render(request,'index.html')



def add_student(request):

    departments = Department.objects.all()

    if request.method == 'POST':

        name = request.POST.get('name')
        age  = request.POST.get('age')
        gender = request.POST.get('gender')
        place  = request.POST.get('place')
        phone = request.POST.get('phone')
        image = request.FILES.get('image')

        department_oj = request.POST.get('department')
        department_obj = Department.objects.get(id=department_oj)


        ##data base new row create avun
        Student.objects.create(
            name = name,
            age  = age,
            gender = gender,
            place = place,
            phone = phone,
            img   = image,
            department = department_obj,
        )


        return redirect('student_list')

    return render(request,'student_add.html',{'departments':departments})




def student_list(request):


    student_list = Student.objects.all()


    return render(request,'student_list.html',{'students':student_list})




def student_edit(request, id):

    students    = Student.objects.get(id=id)

    student_all = Department.objects.all()

    if request.method == 'POST':

        students.name   = request.POST.get('name')
        students.age    = request.POST.get('age')
        students.gender = request.POST.get('gender')
        students.place  = request.POST.get('place')
        students.phone  = request.POST.get('phone')
        students.image  = request.POST.get('image')
        #html from value fetch cheyum

    

        students.department_oj  = request.POST.get('department')
        students.department_obj = Department.objects.get(id=department_oj) 
        #data base data id vechu call cheyum  

        students.save()


        return redirect('student_list')

        
      



    return render(request,'edit.html',{
        'students':students,
        'student_all':student_all,
        })

def student_delete(request, id):

    student = Student.objects.get(id=id)

    return redirect('')











































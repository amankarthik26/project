from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.shortcuts import render, redirect


# Create your views here.
from django.views.decorators.csrf import csrf_exempt

from myapp.models import *


@csrf_exempt
def login_get(request):
    return render(request,'index.html')

@csrf_exempt
def login_post(request):
    username=request.POST['username']
    password=request.POST['password']
    print(request.POST,'==================')
    user=authenticate(request,username=username,password=password)
    if user is not None:
        if user.groups.filter(name='Admin'):
            login(request,user)
            return redirect('/myapp/admin_home/')
        elif user.groups.filter(name='Company'):
            login(request,user)
            return redirect('/myapp/company_home/')
        elif user.groups.filter(name='Guide'):
            login(request, user)
            return redirect('/myapp/guide_home/')
        else:
            return redirect('/myapp/login_get/')
    else:
        return redirect('/myapp/login_get/')


def log_out(request):
    return redirect('/myapp/login_get/')


def add_exam(request):
    return render(request,'admin/add exam.html')


def add_exam_post(request):
    name=request.POST['name']
    details=request.POST['details']
    lastdate=request.POST['lastdate']
    link=request.POST['link']
    ob=exam_table()
    ob.examname=name
    ob.details=details
    ob.lastdate=lastdate
    ob.link=link
    ob.save()

    return redirect('/myapp/view exam_get/')

def admin_home(request):
    return render(request,'adminindex.html')

def changepassword(request):
    return render(request,'admin/changepassword.html')


def guidrating(request):
    return render(request,'admin/guidrating.html')



def send_reply(request):
    return render(request,'admin/send reply.html')

def send_reply_post(request):
    name=request.POST['reply']
    HttpResponse("ok")


def verify_company(request):
    data=Company_table.objects.all()
    return render(request,'admin/veify company.html',{"data":data})

def verify_guid(request):
    return render(request,'admin/verify guid.html')

def view_company(request):
    return render(request,'admin/view company.html')

def view_complaints(request):
    return render(request,'admin/view complaints.html')

def view_exam(request):
    a=exam_table.objects.all()
    return render(request,'admin/view exam.html',{'data':a})

def view_users(request):
    return render(request,'admin/view users.html')

def view_guid(request):
    return render(request,'admin/viewguid.html')


###########################################3


def add_vaccancy(request):
    return render(request,'Company/add vaccancy.html')


def add_vaccancy_post(request):
    vaccancy=request.POST['vaccancy']
    detils=request.POST['detils']
    salary=request.POST['salary']
    experience=request.POST['experience']
    qualification=request.POST['qualification']
    requ=request.POST['requ']
    vaccancy=request.POST['vaccancy']






def company_home(request):
    return render(request,'Company/companyhome.html')
def edit_profile(request):
    return render(request,'Company/editprofile.html')

def edit_profile_post(request):
    name=request.post['name']
    mail1 = request.post['mail1']
    phone1=request.post['phone1']
    since1=request.post['since1']
    place=request.post['place']
    pincode1=request.post['pincode1']
    district1 = request.post['district1']
    state1 = request.post['state1']
    photo1= request.post['photo1']
    proof1 = request.post['proof1']


def interview_schedule(request):
    return render(request,'Company/interviewschedule.html')
def registration(request):
    return render(request,'Company/registration.html')
def registration_post(request):
    name = request.post['name']
    mail1 = request.post['mail1']
    phone1 = request.post['phone1']
    pincode1 = request.post['pincode1']
    district1 = request.post['district1']
    state1 = request.post['state1']
    since1 = request.post['since1']
    place1 = request.post['place1']
    pincode1 = request.post['pincode1']
    district1 = request.post['district1']
    state1 = request.post['state1']
    proof1 = request.post['proof1']
    pass1 = request.post['pass1']
    user1 = request.post['user1']
    pass1 = request.post['pass1']





def view_application(request):
    return render(request,'Company/viewapplication.html')
def view_profile(request):
    return render(request,'Company/viewprofil.html')
def view_review(request):
    return render(request,'Company/viewreview.html')
def view_vaccancy(request):
    return render(request, 'Company/viewvaccancy.html')

############################


def add_questionpaaper(request):
    return render(request, 'Guide/addquestionpaper.html')
def add_questionpaaper_post(request):
    exam = request.post['exam']
    qustionpaper = request.post['qustionpaper']
    answer = request.post['answer']
    year = request.post['year']


def add_tip(request):
    return render(request, 'Guide/addtip.html')
def add_tip_post(request):
    tip = request.post['tip']
    desc = request.post['desc']


def add_video(request):
    return render(request, 'Guide/addvideo.html')
def add_video_post(request):
    title = request.post['title']
    video = request. post['video']


def comapny_feedback(request):
    return render(request, 'Guide/companyfeedback.html')
def guid_registration(request):
    return render(request, 'Guide/guid regstretion.html')
def guid_registration_post(request):
    name = request.post['name']
    gender = request.post['gender']
    Dob = request.post['Dob']
    photo = request.post['photo']
    email = request.post['email']
    qulification = request.post['qulification']
    exprience = request.post['exprience']
    username = request.post['username']
    password = request.post['password']





def guid_home(request):
    return render(request, 'Guide/guidhome.html')
def manage_questionpaper(request):
    return render(request, 'Guide/managequestionpaper.html')
def user_request(request):
    return render(request, 'Guide/userrequest.html')
def guideview_profile(request):
    return render(request, 'Guide/viewprofile.html')
def view_tips(request):
    return render(request, 'Guide/viewtips.html')
def view_user(request):
    return render(request, 'Guide/viewuser.html')
def view_viedo(request):
    return render(request, 'Guide/viewvideo.html')





















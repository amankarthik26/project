"""
URL configuration for careerpath project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from myapp import views

urlpatterns = [

    path('add_exam/',views.add_exam),
    path('add_exam_post/',views.add_exam_post),
    path('admin_home/',views.admin_home),
    path('changepassword/',views.changepassword),
    path('send_reply_post/',views.send_reply_post),
    path('guidrating/',views.guidrating),

    path('login_get/',views.login_get),
    path('login_post/',views.login_post),
    path('log_out/',views.log_out),

    path('send_reply/',views.send_reply),
    path('verify_company/',views.verify_company),
    path('verify_guid/',views.verify_guid),
    path('view_company/',views.view_company),
    path('view_complaints/',views.view_complaints),
    path('view_exam/',views.view_exam),
    path('view_users/',views.view_users),
    path('view_guid/',views.view_guid),

    path('add_vaccancy/',views.add_vaccancy),
    path('company_home/',views.company_home),
    path('edit_profile/',views.edit_profile),
    path('interview_schedule/',views.interview_schedule),
    path('registration/',views.registration),
    path('view_application/',views.view_application),
    path('view_profile/',views.view_profile),
    path('view_review/',views.view_review),
    path('view_vaccancy/',views.view_vaccancy),

    path('add_questionpaaper/', views.add_questionpaaper),
    path('add_tip/', views.add_tip),
    path('add_video/', views.add_video),
    path('comapny_feedback/', views.comapny_feedback),
    path('guid_registration/', views.guid_registration),
    path('guid_home/', views.guid_home),
    path('manage_questionpaper/', views.manage_questionpaper),
    path('user_request/', views.user_request),
    path('guideview_profile/', views.guideview_profile),
    path('view_tips/', views.view_tips),
    path('view_user/', views.view_user),
    path('view_viedo/', views.view_viedo),

]

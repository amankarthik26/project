from django.db import models
from django.contrib.auth.models import User

# Create your models here.



class Company_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.BigIntegerField()
    since=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    pincode=models.IntegerField()
    district=models.CharField(max_length=100)
    latitude=models.FloatField()
    longitude=models.FloatField()
    state = models.CharField(max_length=100)
    photo=models.CharField(max_length=160)
    proof=models.CharField(max_length=160)
    status=models.CharField(max_length=100)



class user_table(models.Model):
     LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
     name=models.CharField(max_length=100)
     email=models.CharField(max_length=100)
     phone=models.BigIntegerField()
     dob = models.IntegerField()
     gender=models.CharField(max_length=100)
     place=models.CharField(max_length=100)
     picode=models.IntegerField()
     district=models.CharField(max_length=100)
     state=models.CharField(max_length=100)
     photo=models.FileField()
     resume=models.FileField()


class guide_table(models.Model):
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    dob = models.IntegerField()
    phone = models.BigIntegerField()
    email = models.CharField(max_length=100)
    qualification=models.CharField(max_length=100)
    experience=models.CharField(max_length=100)
    status=models.CharField(max_length=100)


class campanyreview_table(models.Model):
    date=models.IntegerField()
    CAMPANY=models.ForeignKey(Company_table, on_delete=models.CASCADE)
    user=models.ForeignKey(user_table, on_delete=models.CASCADE)
    review=models.CharField(max_length=100)
    rating=models.CharField(max_length=100)
    datee=models.IntegerField()


class guidereview_table(models.Model):
    date=models.IntegerField()
    review=models.CharField(max_length=100)
    rating=models.CharField(max_length=100)
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    GUIDE=models.ForeignKey(guide_table, on_delete=models.CASCADE)

class userrequst_table(models.Model):
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    guide=models.ForeignKey(guide_table, on_delete=models.CASCADE)
    request=models.CharField(max_length=100)
    date=models.IntegerField()
    status=models.CharField(max_length=100)


class tips_table(models.Model):
    guide=models.ForeignKey(guide_table, on_delete=models.CASCADE)
    tip=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    date=models.IntegerField()


class vaccancy_table(models.Model):
    COMPANY=models.ForeignKey(Company_table, on_delete=models.CASCADE)
    vaccancy=models.CharField(max_length=100)
    details=models.CharField(max_length=100)
    salary=models.CharField(max_length=100)
    experience=models.CharField(max_length=100)
    qualification=models.CharField(max_length=100)
    requirements=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    vaccancyy=models.IntegerField()


class exam_table(models.Model):
    examname=models.CharField(max_length=100)
    details=models.CharField(max_length=100)
    lastdate=models.CharField(max_length=100)
    link=models.CharField(max_length=100)


class videos_table(models.Model):
    guide=models.ForeignKey(guide_table, on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    videos=models.FileField(max_length=100)
    date=models.IntegerField()


class questionpaper_table(models.Model):
    GUIDE=models.ForeignKey(guide_table, on_delete=models.CASCADE)
    EXAM=models.ForeignKey(exam_table, on_delete=models.CASCADE)
    questionpaper=models.FileField()
    answersheet=models.FileField()
    year=models.IntegerField()


class complaint_table(models.Model):
    date=models.IntegerField()
    complaint=models.CharField(max_length=100)
    replay=models.CharField(max_length=100)
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)


class application_table(models.Model):
    VACCANCY=models.ForeignKey(vaccancy_table, on_delete=models.CASCADE)
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    date=models.IntegerField()
    score=models.FloatField()
    status=models.CharField(max_length=100)
    interviewdate=models.CharField(max_length=100)


class chat_table(models.Model):
    FROM=models.ForeignKey(User,on_delete=models.CASCADE,related_name='from_id')
    TO=models.ForeignKey(User,on_delete=models.CASCADE,related_name='to_id')
    message=models.CharField(max_length=100)
    date=models.IntegerField()
    status=models.CharField(max_length=100)


class appfeedback_table(models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    feedback=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    rating=models.FloatField()




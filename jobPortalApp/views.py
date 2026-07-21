from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login,logout
from django.template.context_processors import request
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.mixins import UserPassesTestMixin
from jobPortalApp.models import *
from jobPortalApp.forms import *


# Create your views here.
def register_view(request):
    if request.method=='POST':
        form_data=RegisterForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,'Registration Successful!')
            return redirect('login_view')
    
    
    form_data=RegisterForm()    
    context={
        'form_data':form_data,
    }
    return render(request,'master/base-form.html',context)

def login_view(request):
    if request.method=='POST':
        form_data=LoginForm(request, request.POST)
        if form_data.is_valid():
            user=form_data.get_user()
            if user:
                login(request,user)
                messages.success(request,'Login Success!')
                return redirect('dashboard_view')
    form_data=LoginForm()        
    context={
        'form_data':form_data
    }        
    return render(request,'master/base-form.html',context)

def logout_view(request):
    logout(request)
    messages.success(request,'Logout Successful!')
    return redirect('login_view')
    
@login_required    
def dashboard_view(request):
    
    return render(request,'dashboard.html')

@login_required    
def updateProfile_view(request):
    current_user=request.user
    
    if current_user.user_type=='Recruiter':
        try:
            profile_data=RecruiterProfileModel.objects.get(recruiter=current_user)
        except:
            profile_data=None    
        if request.method=='POST':
            form_data=RecruiterProfileUpdateForm(request.POST,request.FILES,instance=profile_data)
            if form_data.is_valid():
                data=form_data.save(commit=False)
                data.recruiter=current_user
                data.save()
                return redirect('profile_view')
        form_data=RecruiterProfileUpdateForm(instance=profile_data)
    
    else:
        try:
            profile_data=SeekerProfileModel.objects.get(seeker=current_user)
        except:
            profile_data=None
        if request.method=='POST':
            form_data=SeekerProfileUpdateForm(request.POST,request.FILES,instance=profile_data)  
            if form_data.is_valid():
                data=form_data.save(commit=False)
                data.seeker=current_user
                data.save()
                return redirect('profile_view')           
        form_data=SeekerProfileUpdateForm(instance=profile_data)
    context={
        'form_data':form_data,
    }    
    return render(request,'master/base-form.html',context)
    
@login_required    
def profile_view(request):
    return render(request,'profile.html')
 
def browseJob_view(request):
    current_user=request.user
    
    job_data=JobPostModel.objects.all()
    
    if current_user.is_authenticated:
        if current_user.user_type=='Recruiter':
            try:
                job_data=JobPostModel.objects.filter(posted_by=current_user.recruiter_profile)
            except:
                messages.error(request,'Please Update Your Profile')
                return redirect('updateProfile_view')    
    
    context={
        'job_data':job_data
    }        
    
    return render(request,'browseJob.html',context)

@login_required    
def postJob_view(request):
    try:
        recruiter_data=request.user.recruiter_profile
    except:
        messages.error(request,'Please Update Your Profile')
        return redirect('updateProfile_view')
    
    if request.method=='POST':
        form_data=JobPostForm(request.POST,request.FILES)
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.posted_by=recruiter_data
            data.save()
            messages.success(request,'Job Post Successfully!')
            return redirect('browsJob_view')
    
    form_data=JobPostForm()
    context={
        'form_data':form_data
    }    
            
    return render(request,'master/base-form.html',context)
        
@login_required            
def updateJob_view(request,id):
    try:
        recruiter_data=request.user.recruiter_profile
        job=JobPostModel.objects.get(id=id)
    except:
        messages.error(request,'Please Update Your Profile First')
        return redirect('updateProfile_view')    
    
    if request.method=='POST':
        form_data=JobPostForm(request.POST,request.FILES,instance=job)
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.posted_by=recruiter_data
            data.save()
            messages.success(request,'Job Update Successfully!')
            return redirect('browsJob_view')        
    form_data=JobPostForm(instance=job)
    context={
        'form_data':form_data
    }            
    return render(request,'master/base-form.html',context)


@login_required    
def deleteJob_view(request,id):
    try:
        JobPostModel.objects.get(id=id).delete()
        messages.error(request,'Job Delete Successfully')
        return redirect('browsJob_view')        
    except:
        messages.error(request,'Job Not Found')
        return redirect('browsJob_view')        

@login_required
def applyJob_view(request,id):
    try:
        seeker_profile=request.user.seeker_profile
        job=JobPostModel.objects.get(id=id)
    except:
        messages.error(request,'Please Update Your Profile First')
        return redirect('updateProfile_view') 
    if request.method=='POST':
        form_data=ApplyJobForm(request.POST,request.FILES)
        if form_data.is_valid():
            data=form_data.save(commit=False)        
            data.applied_by=seeker_profile
            data.applied_job=job
            data.save()
            messages.success(request,'Apply Job Successfully!')
            return redirect('browsJob_view')
    
    form_data=ApplyJobForm()
    context={
        'form_data':form_data
    }    
    return render(request,'master/base-form.html',context)
    
            
@login_required     
def my_application(request):
    try:
        my_applications=ApplyJobModel.objects.filter(applied_by=request.user.seeker_profile)    
    except:
        messages.error(request,'Please Update Your Profile First')
        return redirect('updateProfile_view')  
    context={
        'my_applications':my_applications
    }       
    return render(request,'my_applications.html',context)

@login_required
def candidateList_view(request,id):
    job_data=JobPostModel.objects.get(id=id)
    candidate_data=ApplyJobModel.objects.filter(applied_job=job_data)
    
    if request.method=="POST":
        candidate_id=request.POST.get('candidate_id')
        status=request.POST.get('status')
        candidate=ApplyJobModel.objects.get(id=candidate_id)
        candidate.status=status
        candidate.save()
        return redirect('candidateList_view',id=id)
    
    context={
        'candidate_data':candidate_data,
         'job_data': job_data,
    }
    return render(request,'candidateList.html',context)
    
from django.urls import path
from jobPortalApp.views import *

urlpatterns = [
    path('',register_view,name='register_view'),
    path('login/',login_view,name='login_view'),
    path('dashboard/',dashboard_view,name='dashboard_view'),
    path('logout/',logout_view,name='logout_view'),
    
    path('Profile/',profile_view,name='profile_view'),
    path('updateProfile/',updateProfile_view,name='updateProfile_view'),
    
    path('browseJob/',browseJob_view,name='browsJob_view'),
    path('postJob/',postJob_view,name='post_job_view'),
    
    path('updateJob/<str:id>/',updateJob_view,name='updateJob_view'),
    path('deleteJob/<str:id>/',deleteJob_view,name='deleteJob_view'),
    path('applyJob/<str:id>/',applyJob_view,name='applyJob_view'),
    
    path('myApplication/',my_application,name='my_application'),
    path('CandidateList/<str:id>/',candidateList_view,name='candidateList_view'),
    
    


]

from django.contrib import admin
from jobPortalApp.models import *
# Register your models here.
admin.site.register([
    UserModel,
    RecruiterProfileModel,
    SeekerProfileModel,
    CategoryModel,
    JobPostModel,
    ApplyJobModel,
])
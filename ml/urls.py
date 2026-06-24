from django.urls import path
from .import views

urlpatterns=[
    path('',views.login,name='login'),
    path('register',views.register,name='reg'),
    path('index',views.index,name='index'),
    path('predict',views.predict,name='predict'),
    path('logout',views.logout,name='logout'),
    path('result',views.result,name='result'),
    path('analysis', views.analysis, name="analysis"),
    path('dataset', views.dataset, name="dataset"),
    path('chart', views.chart, name="chart"),
]


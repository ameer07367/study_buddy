from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),

    # Notes
    path('notes/', views.Notes, name='notes'),
    path('notes/delete/<int:id>/', views.delete, name='delete_note'),
    path('notes/<int:pk>/', views.notesdetail.as_view(), name='note_detail'),

    # Homework
    path('homework/', views.Homework, name='homework'),
    path('homework/delete/<int:id>/', views.delete_homework, name='delete_homework'),

    # Todo
    path('todo/', views.Todo, name='todo'),
    path('todo/delete/<int:id>/', views.delete_todo, name='delete_todo'),

    # Auth
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    # Other utilities
    path('youtube/', views.youtube, name='youtube'),
    path('books/', views.books, name='books'),
    path('dictionary/', views.dictionary, name='dictionary'),
    path('wiki/', views.wiki, name='wiki'),
    path('conversion/', views.conversion, name='conversion'),
    path('profile/', views.profile, name='profile'),
]
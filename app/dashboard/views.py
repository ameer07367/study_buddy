from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import notes, homework, todo
from .forms import NotesForm, homeworkform, todoform, dashboardform, ConversionForm, conversionlengthform, conversionmassform
from django.contrib import messages
from django.views import generic
from youtubesearchpython import VideosSearch
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
import requests
import wikipedia

# -------------------- HOME --------------------
@login_required
def home(request):
    return render(request, "dashboard/home.html")


# -------------------- NOTES --------------------
@login_required
def Notes(request):
    if request.method == 'POST':
        form = NotesForm(request.POST)
        if form.is_valid():
            note_item = notes(
                user=request.user,
                title=form.cleaned_data['title'],
                description=form.cleaned_data['description']
            )
            note_item.save()
            messages.success(request, 'Notes Added Successfully')
            form = NotesForm()
    else:
        form = NotesForm()
    
    Notes_queryset = notes.objects.filter(user=request.user)
    context = {'Notes': Notes_queryset, 'form': form}
    return render(request, 'dashboard/notes.html', context)


@login_required
def delete(request, id):
    note_item = notes.objects.get(pk=id)
    note_item.delete()
    messages.success(request, 'Note deleted successfully')
    return redirect('notes')


class notesdetail(generic.DetailView):
    model = notes


# -------------------- HOMEWORK --------------------
@login_required
def Homework(request):
    if request.method == 'POST':
        form = homeworkform(request.POST)
        if form.is_valid():
            finished = request.POST.get('is_finished', False) == 'on'
            homework_item = homework(
                user=request.user,
                subject=form.cleaned_data['subject'],
                title=form.cleaned_data['title'],
                description=form.cleaned_data['description'],
                due=form.cleaned_data['due'],
                is_finished=finished
            )
            homework_item.save()
            messages.success(request, 'Homework added successfully!')
    else:
        form = homeworkform()
    
    Homework_queryset = homework.objects.filter(user=request.user)
    Homework_done = len(Homework_queryset) == 0
    context = {
        'Homework': Homework_queryset,
        'Homework_done': Homework_done,
        'form': form
    }
    return render(request, 'dashboard/homework.html', context)


@login_required
def delete_homework(request, id):
    homework_item = homework.objects.get(pk=id)
    homework_item.delete()
    messages.success(request, 'Your Homework was deleted successfully')
    return redirect('homework')


# -------------------- TODO --------------------
@login_required
def Todo(request):
    if request.method == 'POST':
        form = todoform(request.POST)
        if form.is_valid():
            finished = request.POST.get("is_finished", False) == 'on'
            new_todo = todo(
                user=request.user,
                title=form.cleaned_data['title'],
                is_finished=finished
            )
            new_todo.save()
            messages.success(request, 'Todo added successfully')
    else:
        form = todoform()
    
    Todo_queryset = todo.objects.filter(user=request.user)
    Todo_done = len(Todo_queryset) == 0
    context = {
        'Todo': Todo_queryset,
        'form': form,
        'Todo_done': Todo_done,
    }
    return render(request, 'dashboard/todo.html', context)


@login_required
def delete_todo(request, id):
    todo_item = todo.objects.get(pk=id)
    todo_item.delete()
    messages.success(request, 'Your Todo was deleted successfully')
    return redirect('todo')


# -------------------- SIGNUP & LOGIN --------------------
def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('signup')
        if User.objects.filter(username=username).exists():
            messages.error(request, "User already exists")
            return redirect('signup')
        
        user = User.objects.create_user(username, email, password1)
        user.save()
        messages.success(request, 'User created successfully')
        return redirect('login')
    
    return render(request, 'signup.html')


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, 'Logged in successfully')
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
            return redirect('login')
    
    return render(request, "dashboard/login.html")


@login_required
def logout_user(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login')


# -------------------- YOUTUBE --------------------
@login_required
def youtube(request):
    form = dashboardform()
    result_list = []
    
    if request.method == 'POST':
        text = request.POST.get('text')
        video = VideosSearch(text, limit=20)
        for i in video.result()['result']:
            result_dict = {
                'input': text,
                'title': i['title'],
                'duration': i['duration'],
                'thumbnail': i['thumbnails'][0]['url'],
                'channel': i['channel']['name'],
                'link': i['link'],
                'views': i['viewCount']['short'],
                'published': i['publishedTime'],
                'description': ''.join([x['text'] for x in i['descriptionSnippet']]) if i['descriptionSnippet'] else ''
            }
            result_list.append(result_dict)
    
    context = {
        'form': form,
        'results': result_list
    }
    return render(request, 'dashboard/youtube.html', context)


# -------------------- BOOKS --------------------
@login_required
def books(request):
    form = dashboardform()
    results = []
    
    if request.method == 'POST':
        text = request.POST.get('text')
        url = f"https://www.googleapis.com/books/v1/volumes?q={text}"
        r = requests.get(url).json()
        if 'items' in r:
            for item in r['items']:
                vol = item.get('volumeInfo', {})
                img_links = vol.get('imageLinks', {})
                results.append({
                    'title': vol.get('title', 'No Title'),
                    'subtitle': vol.get('subtitle', 'No Subtitle'),
                    'description': vol.get('description', 'No Description'),
                    'count': vol.get('pageCount', 'No Page Count'),
                    'categories': vol.get('categories', 'No Categories'),
                    'rating': vol.get('averageRating', 'No Rating'),
                    'thumbnail': img_links.get('thumbnail', 'No Thumbnail'),
                    'preview': vol.get('previewLink', 'No Preview')
                })
    
    context = {'form': form, 'results': results}
    return render(request, 'dashboard/books.html', context)


# -------------------- DICTIONARY --------------------
@login_required
def dictionary(request):
    form = dashboardform()
    context = {'form': form, 'input': ''}
    
    if request.method == 'POST':
        text = request.POST.get('text')
        r = requests.get(f"https://api.dictionaryapi.dev/api/v2/entries/en_US/{text}").json()
        try:
            phonetics = r[0]['phonetics'][0]['text']
            audio = r[0]['phonetics'][0]['audio']
            definition = r[0]['meanings'][0]['definitions'][0]['definition']
            example = r[0]['meanings'][0]['definitions'][0]['example']
            synonyms = r[0]['meanings'][0]['definitions'][0]['synonyms']
            context.update({
                'input': text,
                'phonetics': phonetics,
                'audio': audio,
                'definition': definition,
                'example': example,
                'synonyms': synonyms
            })
        except:
            pass
    
    return render(request, 'dashboard/dictionary.html', context)


# -------------------- WIKIPEDIA --------------------
@login_required
def wiki(request):
    form = dashboardform()
    context = {'form': form}
    
    if request.method == 'POST':
        text = request.POST.get('text')
        try:
            search = wikipedia.page(text)
            context.update({
                'title': search.title,
                'link': search.url,
                'details': search.summary
            })
        except:
            messages.error(request, 'Page not found')
    
    return render(request, 'dashboard/wiki.html', context)


# -------------------- CONVERSION --------------------
@login_required
def conversion(request):
    form = ConversionForm()
    context = {'form': form, 'input': False}
    
    if request.method == 'POST':
        measurement = request.POST.get('measurement')
        if measurement == 'length':
            m_form = conversionlengthform()
        elif measurement == 'mass':
            m_form = conversionmassform()
        else:
            m_form = None
        
        input_value = request.POST.get('input')
        answer = ''
        
        if input_value and int(input_value) >= 0:
            first = request.POST.get('measure1')
            second = request.POST.get('measure2')
            if measurement == 'length':
                if first == 'yard' and second == 'foot':
                    answer = f'{input_value} yard = {int(input_value)*3} foot'
                elif first == 'foot' and second == 'yard':
                    answer = f'{input_value} foot = {int(input_value)/3} yard'
            elif measurement == 'mass':
                if first == 'pound' and second == 'kilogram':
                    answer = f'{input_value} pound = {int(input_value)*0.453592} kilogram'
                elif first == 'kilogram' and second == 'pound':
                    answer = f'{input_value} kilogram = {int(input_value)*2.20462} pound'
        
        context.update({'m_form': m_form, 'input': True, 'answer': answer})
    
    return render(request, 'dashboard/conversion.html', context)


# -------------------- PROFILE --------------------
@login_required
def profile(request):
    Homework_queryset = homework.objects.filter(is_finished=False, user=request.user)
    Todo_queryset = todo.objects.filter(is_finished=False, user=request.user)
    context = {
        'Homework': Homework_queryset,
        'Todo': Todo_queryset,
        'homework_done': len(Homework_queryset) == 0,
        'todo_done': len(Todo_queryset) == 0
    }
    return render(request, 'dashboard/profile.html', context)
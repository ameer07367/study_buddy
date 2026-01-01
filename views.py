from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import generic
from django.contrib.auth.decorators import login_required

from .models import notes, homework, todo
from .forms import NotesForm, homeworkform, todoform, dashboardform


# ================= HOME =================
def home(request):
    return render(request, "dashboard/home.html")


# ================= NOTES =================
@login_required
def Notes(request):
    if request.method == 'POST':
        form = NotesForm(request.POST)
        if form.is_valid():
            note = notes(
                user=request.user,
                title=form.cleaned_data['title'],
                description=form.cleaned_data['description']
            )
            note.save()
            messages.success(request, 'Note added successfully')
            return redirect('notes')
    else:
        form = NotesForm()

    user_notes = notes.objects.filter(user=request.user)
    context = {
        'Notes': user_notes,
        'form': form
    }
    return render(request, 'dashboard/notes.html', context)


@login_required
def delete(request, id):
    note = notes.objects.get(pk=id, user=request.user)
    note.delete()
    messages.success(request, 'Note deleted successfully')
    return redirect('notes')


class notesdetail(generic.DetailView):
    model = notes
    template_name = 'dashboard/notes_detail.html'


# ================= HOMEWORK =================
@login_required
def Homework(request):
    if request.method == 'POST':
        form = homeworkform(request.POST)
        if form.is_valid():
            homework_obj = form.save(commit=False)
            homework_obj.user = request.user
            homework_obj.is_finished = 'is_finished' in request.POST
            homework_obj.save()
            messages.success(request, 'Homework added successfully')
            return redirect('homework')
    else:
        form = homeworkform()

    homework_list = homework.objects.filter(user=request.user)
    context = {
        'Homework': homework_list,
        'Homework_done': not homework_list.exists(),
        'form': form
    }
    return render(request, 'dashboard/homework.html', context)


@login_required
def delete_homework(request, id):
    hw = homework.objects.get(pk=id, user=request.user)
    hw.delete()
    messages.success(request, 'Homework deleted successfully')
    return redirect('homework')


# ================= YOUTUBE (DISABLED SAFELY) =================
@login_required
def youtube(request):
    messages.info(request, "YouTube feature is temporarily disabled.")
    return render(request, 'dashboard/youtube.html', {'form': None})


# ================= TODO =================
@login_required
def Todo(request):
    if request.method == 'POST':
        form = todoform(request.POST)
        if form.is_valid():
            todo_obj = form.save(commit=False)
            todo_obj.user = request.user
            todo_obj.is_finished = 'is_finished' in request.POST
            todo_obj.save()
            messages.success(request, 'Todo added successfully')
            return redirect('todo')
    else:
        form = todoform()

    todo_list = todo.objects.filter(user=request.user)
    context = {
        'Todo': todo_list,
        'Todo_done': not todo_list.exists(),
        'form': form
    }
    return render(request, 'dashboard/todo.html', context)


@login_required
def delete_todo(request, id):
    td = todo.objects.get(pk=id, user=request.user)
    td.delete()
    messages.success(request, 'Todo deleted successfully')
    return redirect('todo')
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Note
from .forms import NoteForm
# Create your views here.

@login_required
def note_list(request):
    notes = Note.objects.all()
    notes = Note.objects.filter(owner=request.user)
    return render(request, 'notes/list.html', {'notes': notes})

@login_required
def note_create(request):
    form = NoteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('note_list')
    return render(request, 'notes/form.html', {'form': form})

@login_required
def note_edit(request,pk):
    note = get_object_or_404(Note, pk=pk)
    form = NoteForm(request.POST or None, instance = note)
    if form.is_valid():
        note= form.save(commit=False)
        note.owner = request.user
        note.save()
        return redirect('note_list')
    return render(request,'notes/form.html', {'form':form})

@login_required
def note_delete(request,pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method=='POST':
        note.delete()
        return redirect('note_list')
    return render(request, 'notes/delete.html', {'note': note})
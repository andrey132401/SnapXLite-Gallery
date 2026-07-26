from django.shortcuts import render, get_object_or_404
from .models import Photo
from django.shortcuts import redirect
from .forms import PhotoForm
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Category
from django.http import HttpResponseForbidden

def home(request):
    photos = Photo.objects.all()

    return render(
        request,
        "gallery/home.html",
        {
            "photos": photos
        }
    )


def photo_detail(request, id):
    photo = get_object_or_404(Photo, id=id)

    return render(
        request,
        "gallery/detail.html",
        {
            "photo": photo
        }
    )

@login_required
def add_photo(request):

    if Category.objects.count() == 0:
        return render(request, "gallery/no_categories.html")

    if request.method == "POST":

        form = PhotoForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            photo = form.save(commit=False)
            photo.author = request.user
            photo.save()

            return redirect('home')

    else:
        form = PhotoForm()

    return render(
        request,
        "gallery/add_photo.html",
        {
            "form": form
        }
    )

@login_required
def edit_photo(request, pk):
    photo = get_object_or_404(Photo, pk=pk)

    if photo.author != request.user:
        return HttpResponseForbidden("Вы не можете редактировать чужое фото")

    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES, instance=photo)

        if form.is_valid():
            form.save()
            return redirect('gallery')

    else:
        form = PhotoForm(instance=photo)

    return render(request, 'gallery/edit_photo.html', {
        'form': form,
        'photo': photo,
    })

@login_required
def delete_photo(request, pk):
    photo = get_object_or_404(Photo, pk=pk)

    if photo.author != request.user:
        return HttpResponseForbidden("Вы не можете удалить чужое фото")

    if request.method == 'POST':
        photo.delete()
        return redirect('gallery')

    return render(request, 'gallery/delete_photo.html', {'photo': photo})

def register(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("login")

    else:

        form = UserCreationForm()

    return render(
        request,
        "gallery/register.html",
        {
            "form": form
        }
    )
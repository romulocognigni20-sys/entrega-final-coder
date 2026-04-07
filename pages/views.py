from django.shortcuts import render, get_object_or_404, redirect
from .models import Page
from .forms import PageForm
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView



class PagesListView(ListView):
    model = Page
    template_name = 'pages/pages_list.html'
    context_object_name = 'pages'



class PageDetailView(DetailView):
    model = Page
    template_name = 'pages/page_detail.html'
    context_object_name = 'page'



@login_required
def crear_page(request):
    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/pages/')
    else:
        form = PageForm()

    return render(request, 'pages/crear_page.html', {'form': form})


@login_required
def editar_page(request, id):
    page = get_object_or_404(Page, id=id)

    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES, instance=page)
        if form.is_valid():
            form.save()
            return redirect('/pages/')
    else:
        form = PageForm(instance=page)

    return render(request, 'pages/editar_page.html', {'form': form})


@login_required
def eliminar_page(request, id):
    page = get_object_or_404(Page, id=id)

    if request.method == "POST":
        page.delete()
        return redirect('/pages/')

    return render(request, 'pages/eliminar_page.html', {'page': page})



def home(request):
    return render(request, "pages/home.html")


def about(request):
    return render(request, 'pages/about.html')
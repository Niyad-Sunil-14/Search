from django.shortcuts import render
from book.forms import PostSearchForm
from book.models import Book
from django.contrib.postgres.search import TrigramDistance,TrigramSimilarity,SearchVector,SearchQuery,SearchRank

def post_search(request):
  form = PostSearchForm

  results = []

  if 'q' in request.GET:
    form = PostSearchForm(request.GET)
    if form.is_valid():
      q = form.cleaned_data['q']
      
      vector = SearchVector('title')
      query = SearchQuery(q)
      results = Book.objects.annotate(distance=TrigramDistance('title',q)).filter(distance__lte=0.8).order_by('-distance')

  return render(request, 'index.html', {'form':form, 'results':results})




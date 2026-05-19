from django.shortcuts import render
from .models import Match

def match_list(request):
    # جلب كل المباريات وترتيبها من الأحدث للأقدم
    matches = Match.objects.all().order_by('-match_date')
    return render(request, 'matches/index.html', {'matches': matches})
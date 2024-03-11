from django.shortcuts import render
from django.db.models import Q

from web.models import (
    CategoriesNeed,
)
# from web.forms import (
    
# )

def table_need_categories_state_employees_view(request):
    categories = CategoriesNeed.objects.filter(Q(role=CategoriesNeed.Select.SE) | Q(role=CategoriesNeed.Select.GC))
    if request.method == 'GET':
        return render(
            request, 
            'web/table_need.html', 
            {
                'table_name': 'Бюджетники',
                'categories': categories
            }
        )

def table_need_categories_union_members_view(request):
    categories = CategoriesNeed.objects.filter(Q(role=CategoriesNeed.Select.UM) | Q(role=CategoriesNeed.Select.GC))
    if request.method == 'GET':
        return render(
            request, 
            'web/table_need.html', 
            {
                'table_name': 'Члены профсоюза',
                'categories': categories
            }
        )
        
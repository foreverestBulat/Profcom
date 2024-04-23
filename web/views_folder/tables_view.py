# region Imports
from django.shortcuts import render

from web.models import (
    CategoriesNeed,
)
# endregion


def table_need_categories_state_employees_view(request):
    categories = CategoriesNeed.objects.filter(
        role=CategoriesNeed.Select.SE
    )
    if request.method == "GET":
        return render(
            request,
            'web/table_need.html',
            {
                'table_name': 'Бюджетники',
                'categories': categories
            }
        )


def table_need_categories_union_members_view(request):
    categories = CategoriesNeed.objects.filter(
        role=CategoriesNeed.Select.UM
    )
    if request.method == "GET":
        return render(
            request,
            'web/table_need.html',
            {
                'table_name': 'Члены профсоюза',
                'categories': categories
            }
        )
        
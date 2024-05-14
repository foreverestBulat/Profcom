from django.core.cache import cache
from django.shortcuts import redirect
from django.http import HttpRequest
from functools import wraps


def redirect_to_source(view_func):
    @wraps(view_func)
    def wrapper(request: HttpRequest, *args, **kwargs):
        if request.user.is_anonymous:
            return redirect("source")
        return view_func(request, *args, **kwargs)

    return wrapper


def redirect_for_generator_to_source(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not cache.has_key(f"data_{request.session.session_key}"):
            return redirect("source")
        cache_data = cache.get(f"data_{request.session.session_key}")
        if cache_data is None:
            return redirect("source")
        return view_func(request, *args, **kwargs)

    return wrapper

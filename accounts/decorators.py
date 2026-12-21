from functools import wraps

from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied


def role_required(*roles):
    """
    Only let users with one of the given roles into a view.

    Anonymous users are sent to the login page. Logged-in users with the wrong
    role get a 403, so a donor can't open recipient pages by typing the URL.

        @role_required(User.Role.DONOR)
        def create_listing(request): ...
    """

    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect_to_login(request.get_full_path())
            if request.user.role not in roles and not request.user.is_superuser:
                raise PermissionDenied
            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator

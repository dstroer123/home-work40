def user_context(request):
    if request.user.is_authenticated:
        return {
            "current_user": {
                "id": request.user.id,
                "username": request.user.username,
                "email": request.user.email,
                "groups": list(
                    request.user.groups.values(
                        "id",
                        "name"
                    )
                )
            }
        }

    return {
        "current_user": None
    }
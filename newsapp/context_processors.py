from .models import Categories

def categories(request):
	"""Provide all Categories to templates as `Categories` key."""
	return {"Categories": Categories.objects.all()}

from django.contrib import admin
from .models import Material, Summary, Flashcard, QuizQuestion

# Register your models here.
admin.site.register(Material)
admin.site.register(Summary)
admin.site.register(Flashcard)
admin.site.register(QuizQuestion)

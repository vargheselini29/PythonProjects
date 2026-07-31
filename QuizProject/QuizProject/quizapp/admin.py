from django.contrib import admin
from .models import Question
from .models import CSSQuestion
from .models import HTMLQuestion
#from .models import QuizQuestion


admin.site.register(Question)
admin.site.register(CSSQuestion)
admin.site.register(HTMLQuestion)


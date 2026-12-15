from django.shortcuts import render
from core.models import Personagem
from django.contrib.auth.decorators import login_required
from pathlib import Path
import markdown
from django.conf import settings

# @login_required(login_url='/login/')
def view_home(request):
    path_readme = Path(settings.BASE_DIR) / "README.md"
    texto_readme = path_readme.read_text(encoding="utf-8")

    readme = markdown.markdown(
        texto_readme,
        extensions=["fenced_code", "tables", "nl2br"]
    )

    readme = readme.replace('src="assets/', 'src="/static/')
    readme = readme.replace('<p><img', '<p style="display: flex; justify-content: center;"><img')

    return render(request, 'home/index.html', context={'readme': readme})
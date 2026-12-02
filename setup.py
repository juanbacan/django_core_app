from pathlib import Path
import subprocess

from setuptools import setup, find_packages


def package_version():
    base_version = "0.4.18"
    root = Path(__file__).resolve().parent
    if not (root / ".git").exists():
        return base_version

    # pip compares distribution versions before replacing an installed Git build.
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "HEAD"], cwd=root, text=True, timeout=10,
    ).strip()
    return f"{base_version}+g{commit}"


setup(
    name="django-core-app",  # Nombre que tendrá en PyPI
    version=package_version(),
    packages=find_packages(),
    include_package_data=True,  # Incluye archivos declarados en MANIFEST.in
    install_requires=[
        "Django>=2.2",         # Dependencia esencial, puedes agregar más si las necesitas
        "bson",
        "beautifulsoup4",
        "django-allauth",
        "django-autocomplete-light",
        "django-cropperjs",
        "django-nested-admin",
        "django-mptt",
        "django-pwa",
        "django-resized",
        "django-tinymce==3.5.0",
        "django-social-share",
        "django-webpush",
        "firebase-admin",
        "numpy",
        "requests",
        "pandas",
        "pillow",
        "psycopg2-binary",
        "evolutionapi",
        "celery",
        "redis",
    ],
    author="juanbacan",
    author_email="juan.ingaor@gmail.com",
    description="Una aplicación reusable de Django para crear un proyecto base",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/tuusuario/django-core-app",  # URL del repositorio (cuando esté en GitHub)
    classifiers=[
        "Framework :: Django",
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
    ],
)

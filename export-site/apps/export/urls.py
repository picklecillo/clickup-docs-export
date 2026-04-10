from django.urls import path

from . import views

urlpatterns = [
    path("", views.IndexView.as_view()),
    path("export/", views.ExportWidgetView.as_view()),
    path("export/download/", views.ExportDownloadView.as_view()),
]

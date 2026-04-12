import os

from clickup_exporter.commands import export as export_command
from clickup_exporter.settings.config import Config
from django.http import FileResponse, Http404, HttpRequest
from django.views.generic import TemplateView, View
from django_htmx.middleware import HtmxDetails

from apps.export.forms import ExportForm


class HtmxHttpRequest(HttpRequest):
    htmx: HtmxDetails


class IndexView(TemplateView):
    template_name = "export/index.html"

    def get(self, request: HtmxHttpRequest, *args, **kwargs):
        context = self.get_context_data(**kwargs)
        return self.render_to_response(context)


class ExportWidgetView(TemplateView):
    template_name = "export/export_widget.html"

    def get(self, request: HtmxHttpRequest, *args, **kwargs):
        context = self.get_context_data(**kwargs)
        return self.render_to_response(context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = ExportForm()
        return context

    def post(self, request, *args, **kwargs):
        form = ExportForm(data=request.POST)
        context = self.get_context_data(**kwargs)

        if form.is_valid():
            data = form.cleaned_data
            config = Config(**data)
            zip_path = export_command(config=config)

            request.session["export_zip_path"] = zip_path
            request.session["export_workspace_id"] = data["workspace_id"]

            response = self.render_to_response({**context, "export_done": True, "workspace_id": data["workspace_id"]})
            response["HX-Trigger"] = "downloadReady"
            return response

        return self.render_to_response(context)


class ExportDownloadView(View):
    def get(self, request, *args, **kwargs):
        zip_path = request.session.get("export_zip_path")
        workspace_id = request.session.get("export_workspace_id", "export")

        if not zip_path or not os.path.exists(zip_path):
            raise Http404("Export file not found.")

        return FileResponse(
            open(zip_path, "rb"),
            as_attachment=True,
            filename=f"{workspace_id}_export.zip",
            content_type="application/zip",
        )

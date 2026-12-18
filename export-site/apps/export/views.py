import os
import shutil
import uuid

from clickup_exporter.clickup.api_client import FailedSearchException
from clickup_exporter.commands import export as export_command
from clickup_exporter.settings.config import Config
from django.conf import settings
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

            # Clean up the previous export before starting a new one.
            prev_zip = request.session.get("export_zip_path")
            prev_dir = request.session.get("export_dir")
            if prev_zip:
                try:
                    os.unlink(prev_zip)
                except OSError:
                    pass
            if prev_dir:
                shutil.rmtree(prev_dir, ignore_errors=True)

            export_dir = settings.MEDIA_ROOT / "exports" / str(uuid.uuid4())
            config = Config(**data, export_dir=str(export_dir))

            try:
                zip_path, pages_exported, total_pages = export_command(config=config)
            except FailedSearchException:
                return self.render_to_response({**context, "export_error": True})

            request.session["export_zip_path"] = zip_path
            request.session["export_dir"] = str(export_dir)
            request.session["export_workspace_id"] = data["workspace_id"]

            response = self.render_to_response({
                **context,
                "export_done": True,
                "workspace_id": data["workspace_id"],
                "pages_exported": pages_exported,
                "total_pages": total_pages,
            })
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

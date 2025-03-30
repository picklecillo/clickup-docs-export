from django.http import HttpRequest, HttpResponseRedirect
from django.views.generic import TemplateView
from django_htmx.middleware import HtmxDetails

from commands import export as export_command
from export.forms import ExportForm
from settings.config import Config


class HtmxHttpRequest(HttpRequest):
    htmx: HtmxDetails


class IndexView(TemplateView):
    template_name = "export/index.html"

    def get(self, request: HtmxHttpRequest, *args, **kwargs):
        context = self.get_context_data(**kwargs)

        result = request.GET.get("result")
        context["result"] = result

        return self.render_to_response(context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["form"] = ExportForm()
        context["export_job"] = None
        return context

    def post(self, request, *args, **kwargs):
        form = ExportForm(data=request.POST)
        context = self.get_context_data(**kwargs)

        if form.is_valid():
            data = form.cleaned_data

            config = Config(**data)
            result = export_command(config=config)

            return HttpResponseRedirect(f"/app/?result={result}")

        return self.render_to_response(context)

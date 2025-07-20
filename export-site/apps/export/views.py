from django.http import HttpRequest
from django.views.generic import TemplateView
from django_htmx.middleware import HtmxDetails

from clickup_exporter.commands import export as export_command
from clickup_exporter.settings.config import Config
from apps.export.forms import ExportForm


class HtmxHttpRequest(HttpRequest):
    htmx: HtmxDetails


class SampleView(TemplateView):
    template_name = "export/sample.html"

    def get(self, request: HtmxHttpRequest, *args, **kwargs):
        context = self.get_context_data(**kwargs)

        result = request.GET.get("result")
        context["result"] = result

        return self.render_to_response(context)

class IndexView(TemplateView):
    template_name = "export/index.html"

    def get(self, request: HtmxHttpRequest, *args, **kwargs):
        context = self.get_context_data(**kwargs)

        result = request.GET.get("result")
        context["result"] = result

        return self.render_to_response(context)

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)

    #     context["form"] = ExportForm()
    #     context["export_job"] = None
    #     return context

    # def post(self, request, *args, **kwargs):
    #     form = ExportForm(data=request.POST)
    #     context = self.get_context_data(**kwargs)

    #     if form.is_valid():
    #         data = form.cleaned_data

    #         config = Config(**data)
    #         result = export_command(config=config)

    #         return HttpResponseRedirect(f"?result={result}")

    #     return self.render_to_response(context)


class ExportWidgetView(TemplateView):
    template_name = "export/export_widget.html"

    # def get(self, request: HtmxHttpRequest, *args, **kwargs):
        # context = self.get_context_data(**kwargs)

        # result = request.GET.get("result")
        # context["result"] = result

        # return self.render_to_response(context)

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
            result = export_command(config=config)
            context["result"] = result

        return self.render_to_response(context)

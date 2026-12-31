from django.apps import apps
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

for model_name in getattr(settings, "TAGGIT_FOR_MODELS", []):
    from django.contrib.admin.sites import site as default_site
    from django.contrib.admin.utils import flatten

    model = apps.get_model(*model_name.rsplit(".", 1))

    if not default_site.is_registered(model):
        msg = (
            "Please put ``taggit_anywhere`` in your settings.py only as last "
            "INSTALLED_APPS"
        )
        raise ImproperlyConfigured(msg)

    modeladmin = default_site._registry[model].__class__  # noqa: SLF001

    default_site.unregister(model)

    FIELDSET_TAGS = (
        None,
        {
            "fields": ("tags",),
        },
    )

    class TaggedAdmin(modeladmin):
        fieldsets = getattr(modeladmin, "fieldsets", [])

    if TaggedAdmin.fieldsets:
        TaggedAdmin.fieldsets = [*TaggedAdmin.fieldsets, FIELDSET_TAGS]
    elif TaggedAdmin.fields and "tags" not in flatten(TaggedAdmin.fields):
        TaggedAdmin.fields = [*TaggedAdmin.fields, "tags"]

    if apps.is_installed("taggit_helpers"):
        from taggit_helpers.admin import TaggitListFilter

        TaggedAdmin.list_filter = [*TaggedAdmin.list_filter, TaggitListFilter]

    if apps.is_installed("taggit_labels"):
        from taggit.forms import TagField
        from taggit_labels.widgets import LabelWidget

        class TaggedAdminForm(TaggedAdmin.form):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                for f in self.fields:
                    if not issubclass(self.fields[f].__class__, TagField):
                        continue
                    if not issubclass(self.fields[f].widget.__class__, LabelWidget):
                        self.fields[f].widget = LabelWidget()

        TaggedAdmin.form = TaggedAdminForm

    default_site.register(model, TaggedAdmin)

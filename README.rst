django-taggit-anywhere
======================

.. image:: https://badge.fury.io/py/django-taggit-anywhere.svg
    :target: https://badge.fury.io/py/django-taggit-anywhere

.. image:: https://img.shields.io/pypi/pyversions/django-taggit-anywhere.svg
    :target: https://pypi.python.org/pypi/django-taggit-anywhere/

.. image:: https://img.shields.io/pypi/djversions/django-taggit-anywhere.svg
    :target: https://pypi.python.org/pypi/django-taggit-anywhere/

.. image:: https://github.com/bashu/django-taggit-anywhere/actions/workflows/test.yml/badge.svg
    :target: https://github.com/bashu/django-taggit-anywhere/actions/workflows/test.yml

Add tags to any Django model registered in the admin, without changing its code.

django-taggit_ needs a ``tags`` field in the model itself, which is a problem when the model belongs to Django or another package. With ``django-taggit-anywhere`` you just list such models in your settings:

.. code-block:: python

    TAGGIT_FOR_MODELS = [
        'flatpages.FlatPage',
    ]

Each listed model gets a ``tags`` field, and its admin form lets you edit it.

.. image:: https://raw.githubusercontent.com/bashu/django-taggit-anywhere/develop/screenshots/labels.png
    :alt: Admin form with clickable tag labels

Two optional packages change the admin further once they are installed and added to ``INSTALLED_APPS``:

* django-taggit-labels_ replaces the text input for tags with a list of all existing tags, shown as labels. Click a label to add or remove the tag. New tags can no longer be typed in this form, so create them in the *Tags* section of the admin.
* django-taggit-helpers_ adds a *By Tags* filter to the sidebar of the object list. It offers only the tags used by that model, and picking one shows the objects that have it.

Authored by `Basil Shubin <http://github.com/bashu>`_ (who is available for freelance/contract work), inspired by django-taggit-helpers_

Installation
------------

First install the module, preferably in a virtual environment. It can be installed from PyPI:

.. code-block:: shell

    pip install django-taggit-anywhere

Requirements
~~~~~~~~~~~~

You must have *django-taggit* installed and configured, see the django-taggit_ documentation for details and setup instructions.

Setup
-----

Make sure the project is configured for django-taggit_.

You'll need to add ``taggit_anywhere`` as a **LAST** item to ``INSTALLED_APPS`` in your project's ``settings.py`` file:

.. code-block:: python

    INSTALLED_APPS += [
        # optional integration with django-taggit-helpers
        'taggit_helpers',  # pip install django-taggit-helpers

        # optional integration with django-taggit-labels
        'taggit_labels',  # pip install django-taggit-labels

        'taggit_anywhere',  # must be last in a list
    ]

There is only one mandatory configuration option you need to set in your ``settings.py``:

.. code-block:: python

    TAGGIT_FOR_MODELS = [
        '<app_name>.<model_name>',
    ]

Migrations
~~~~~~~~~~

``makemigrations`` creates a migration for the new ``tags`` field. For models in your own apps, just commit it.

For third-party models, such as ``flatpages.FlatPage``, Django would write that migration into the installed package, where it is lost on the next reinstall. Keep the app's migrations in your project instead:

.. code-block:: python

    MIGRATION_MODULES = {
        'flatpages': '<project_name>.migrations.flatpages',
    }

Create that package (with an ``__init__.py`` in each new directory) and copy all of the app's existing migrations into it **before** running ``makemigrations flatpages``. When you upgrade the third-party app, copy its new migrations as well.

Alternatively, skip this migration, as tags work without it, and always name your own apps: ``makemigrations <app_name>``.

Contributing
------------

If you like this module, forked it, or would like to improve it, please let us know!
Pull requests are welcome too. :-)

License
-------

``django-taggit-anywhere`` is released under the MIT license.

.. _django-taggit: https://github.com/alex/django-taggit
.. _django-taggit-helpers: https://github.com/mfcovington/django-taggit-helpers
.. _django-taggit-labels: https://github.com/bennylope/django-taggit-labels

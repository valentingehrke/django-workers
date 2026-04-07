import logging

from importlib import import_module

log = logging.getLogger(__name__)

def autodiscover():
    """
    Autodiscover `tasks.py` files in much the same way Django admin discovers `admin.py`

    """
    import imp
    from django.conf import settings

    for app in settings.INSTALLED_APPS:
        try:
            import_module("%s.tasks" % app)

            log.debug('discovered {0}.tasks'.format(app))
        except ImportError:
            continue

from django.conf import settings
#import settings
import sys
sys.path.append('../../../common')


def dev(request):
    """dev.

    Args:
        request:
    """
    return {'WEB_DOMAIN': settings.WEB_DOMAIN}


def cfg_assets_root(request):
    return {'ASSETS_ROOT': settings.ASSETS_ROOT}


def global_vars(request):
    if settings.DEBUG:
        docroot = "https://lasair.readthedocs.io/en/develop"
    else:
        docroot = "https://lasair.readthedocs.io/en/main"

    # 2026-11-30 KWS/Claude Read the no-CDS variable to load in the non-CDS mirror of the images. 
    return {'docroot': docroot, 'lasair_grafana_url': settings.LASAIR_GRAFANA_URL,
            'ALADIN_NO_CDS': getattr(settings, 'ALADIN_NO_CDS', False)}

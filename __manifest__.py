# -*- coding: utf-8 -*-
# STeSI Consulting - Francesco Moccia
# License OPL-1 (https://www.odoo.com/documentation/user/20.0/legal/licenses/licenses.html).
{
    'name': "VoIP Fix WSS",
    'summary': "Use the wss transport in the SIP contact when the VoIP WebSocket URL is secure",
    'license': 'OPL-1',
    'author': "STeSI Consulting",
    'website': "https://github.com/stesi/voip_fix",
    'category': 'Productivity/VOIP',
    'version': '20.0.1.0.0',
    'depends': ['voip'],
    'assets': {
        'web.assets_backend': [
            'voip_fix/static/src/js/*',
        ],
    },
}

{
    'name': 'Global Record Finder',
    'version': '18.0.1.0.0',
    'category': 'Extra Tools',
    'summary': 'Search records by reference directly from global search (Command Palette)',
    'description': """
Global Record Finder
===================
Allows searching for records like Sale Orders, Purchase Orders, and Stock Pickings
using their unique reference from the global search bar.
""",
    'author': 'Antigravity',
    'depends': ['web', 'sale', 'purchase', 'stock', 'account'],
    'data': [],
    'assets': {
        'web.assets_backend': [
            'global_record_finder/static/src/js/record_provider.js',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}

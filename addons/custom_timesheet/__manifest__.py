{
    'name': 'Custom Timesheet App',
    'version': '1.0',
    'category': 'Services',
    'summary': 'Mencatat deskripsi pekerjaan dan durasi',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/timesheet_views.xml',
    ],
    'installable': True,
    'application': True
}
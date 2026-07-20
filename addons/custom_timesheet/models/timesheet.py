from odoo import models, fields

class CustomTimesheet(models.Model):
    _name = 'custom.timesheet'
    _description = 'Catatan Timesheet Custom'

    start_date = fields.Date(string='Tanggal mulai', required=True, default=fields.Date.context_today)
    description = fields.Text(string='Deskripsi Pengerjaan', required=True)
    duration = fields.Float(string='Durasi (Jam)', required=True)
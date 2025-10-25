# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class hotel_management_system_b3(models.Model):
#     _name = 'hotel_management_system_b3.hotel_management_system_b3'
#     _description = 'hotel_management_system_b3.hotel_management_system_b3'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100


# -*- coding: utf-8 -*-

from odoo import fields, models,api,_

class HotelRoom(models.Model):

    _name = "hotel.room"
    _description = "Hotel Room"
    _inherit = 'mail.thread' # mail_thread model

    name = fields.Char(string="Room Name", required = True)
    icon  = fields.Image()

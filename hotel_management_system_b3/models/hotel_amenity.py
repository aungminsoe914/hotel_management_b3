# -*- coding: utf-8 -*-

from odoo import fields, models,api,_

class HotelAmenity(models.Model):
    
    _name = "hotel.amenity" 
    _description = "Hotel Amenity"
    _inherit = 'mail.thread' # mail_tread model

    name = fields.Char(string="Amenity Name", required = True)
    icon  = fields.Image()

    about = fields.Html()



    

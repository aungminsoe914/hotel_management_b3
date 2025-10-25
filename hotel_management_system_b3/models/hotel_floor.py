# -*- coding: utf-8 -*-

from odoo import fields, models,api,_


# ORM object relational mapping


class HotelFloor(models.Model):
    
    _name = "hotel.floor" # postgresql hotel_floor table တခု auto create

    name = fields.Char(string="Name")
    manager_name = fields.Char(string="Manager Name")

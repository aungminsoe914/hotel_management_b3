# -*- coding: utf-8 -*-
# from odoo import http


# class HotelManagementSystemB3(http.Controller):
#     @http.route('/hotel_management_system_b3/hotel_management_system_b3', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/hotel_management_system_b3/hotel_management_system_b3/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('hotel_management_system_b3.listing', {
#             'root': '/hotel_management_system_b3/hotel_management_system_b3',
#             'objects': http.request.env['hotel_management_system_b3.hotel_management_system_b3'].search([]),
#         })

#     @http.route('/hotel_management_system_b3/hotel_management_system_b3/objects/<model("hotel_management_system_b3.hotel_management_system_b3"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('hotel_management_system_b3.object', {
#             'object': obj
#         })


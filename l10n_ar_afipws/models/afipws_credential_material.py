from odoo import fields, models


# The metadata models have no relational field pointing here. Odoo 13 domains
# must not be able to follow a metadata relation into stored credentials.
# Neither credential model has an ACL for regular ORM access.
class AfipwsCertificateKey(models.Model):
    _name = "afipws.certificate.key"
    _description = "AFIP certificate key storage"

    alias_id = fields.Many2one("afipws.certificate_alias", required=True, ondelete="cascade")
    value = fields.Text()

    _sql_constraints = [
        ("alias_unique", "unique(alias_id)", "An alias has only one key."),
    ]


class AfipwsConnectionTicket(models.Model):
    _name = "afipws.connection.ticket"
    _description = "AFIP connection ticket storage"

    connection_id = fields.Many2one("afipws.connection", required=True, ondelete="cascade")
    token = fields.Text()
    sign = fields.Text()

    _sql_constraints = [
        ("connection_unique", "unique(connection_id)", "A connection has only one ticket."),
    ]

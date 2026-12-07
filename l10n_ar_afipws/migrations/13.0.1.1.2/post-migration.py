def migrate(cr, version):
    """Move legacy values out of searchable metadata after tables exist."""
    cr.execute("""
        INSERT INTO afipws_certificate_key (alias_id, value)
        SELECT id, key FROM afipws_certificate_alias WHERE key IS NOT NULL
        ON CONFLICT (alias_id) DO NOTHING
        """)
    cr.execute("""
        INSERT INTO afipws_connection_ticket (connection_id, token, sign)
        SELECT id, token, sign FROM afipws_connection
         WHERE token IS NOT NULL OR sign IS NOT NULL
        ON CONFLICT (connection_id) DO NOTHING
        """)
    cr.execute("UPDATE afipws_certificate_alias SET key = NULL WHERE key IS NOT NULL")
    cr.execute(
        "UPDATE afipws_connection SET token = NULL, sign = NULL "
        "WHERE token IS NOT NULL OR sign IS NOT NULL"
    )

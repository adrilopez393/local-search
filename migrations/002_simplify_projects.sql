-- ============================================================
-- Local Analyser - Migración 002
-- Arquitectura Single Token (Agency Master Account)
--
-- Los tokens ya NO se almacenan por proyecto.
-- El refresh_token de la agencia vive en secrets.toml.
-- La DB solo mapea client → gbp_account_id (BUSINESS_GROUP).
-- ============================================================

-- Eliminar columnas de tokens de la tabla projects
ALTER TABLE projects DROP COLUMN IF EXISTS refresh_token_enc;
ALTER TABLE projects DROP COLUMN IF EXISTS access_token_enc;
ALTER TABLE projects DROP COLUMN IF EXISTS token_expiry;

-- Añadir columna para el tipo de cuenta GBP
-- PERSONAL       → cuenta personal del propietario
-- BUSINESS_GROUP → grupo de clientes gestionado por la agencia
ALTER TABLE projects
    ADD COLUMN IF NOT EXISTS gbp_account_type VARCHAR(50) DEFAULT 'BUSINESS_GROUP';

-- Comentario descriptivo en la columna gbp_account_id
COMMENT ON COLUMN projects.gbp_account_id IS
    'ID de la cuenta GBP del grupo del cliente. Formato: accounts/{id}';

COMMENT ON COLUMN projects.gbp_account_type IS
    'Tipo de cuenta GBP: PERSONAL o BUSINESS_GROUP';

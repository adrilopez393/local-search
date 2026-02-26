-- ============================================================
-- Local Analyser - Schema inicial
-- Migración: 001
-- ============================================================

-- Extensión para UUIDs
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- ============================================================
-- CLIENTES
-- Representa cada cliente/empresa gestionada por la agencia
-- ============================================================
CREATE TABLE IF NOT EXISTS clients (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name        VARCHAR(255) NOT NULL,
    email       VARCHAR(255),
    notes       TEXT,
    is_active   BOOLEAN DEFAULT TRUE,
    created_at  TIMESTAMPTZ DEFAULT NOW(),
    updated_at  TIMESTAMPTZ DEFAULT NOW()
);

-- ============================================================
-- PROYECTOS
-- Cada proyecto vincula un cliente con una cuenta de GBP.
-- Un cliente puede tener varios proyectos (ej: dos marcas distintas).
-- ============================================================
CREATE TABLE IF NOT EXISTS projects (
    id                      UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    client_id               UUID NOT NULL REFERENCES clients(id) ON DELETE CASCADE,
    name                    VARCHAR(255) NOT NULL,
    gbp_account_id          VARCHAR(255),           -- "accounts/{account_id}"
    refresh_token_enc       TEXT,                   -- cifrado con Fernet
    access_token_enc        TEXT,                   -- cifrado con Fernet
    token_expiry            TIMESTAMPTZ,
    is_active               BOOLEAN DEFAULT TRUE,
    created_at              TIMESTAMPTZ DEFAULT NOW(),
    updated_at              TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_projects_client ON projects(client_id);

-- ============================================================
-- UBICACIONES
-- Fichas individuales de Google Business Profile
-- ============================================================
CREATE TABLE IF NOT EXISTS locations (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id          UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    gbp_location_id     VARCHAR(255) NOT NULL,      -- "locations/{location_id}"
    name                VARCHAR(255),
    address             TEXT,
    phone               VARCHAR(50),
    website             VARCHAR(500),
    primary_category    VARCHAR(255),
    additional_categories JSONB DEFAULT '[]',
    is_verified         BOOLEAN DEFAULT FALSE,
    is_suspended        BOOLEAN DEFAULT FALSE,
    is_active           BOOLEAN DEFAULT TRUE,
    last_synced_at      TIMESTAMPTZ,
    created_at          TIMESTAMPTZ DEFAULT NOW(),
    updated_at          TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(project_id, gbp_location_id)
);

CREATE INDEX IF NOT EXISTS idx_locations_project ON locations(project_id);

-- ============================================================
-- MÉTRICAS DIARIAS
-- Histórico de rendimiento por ubicación y día
-- Una fila = una ubicación + un día
-- ============================================================
CREATE TABLE IF NOT EXISTS metrics_daily (
    id                          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    location_id                 UUID NOT NULL REFERENCES locations(id) ON DELETE CASCADE,
    date                        DATE NOT NULL,

    -- Impresiones (visibilidad)
    impressions_desktop_maps    INTEGER DEFAULT 0,
    impressions_desktop_search  INTEGER DEFAULT 0,
    impressions_mobile_maps     INTEGER DEFAULT 0,
    impressions_mobile_search   INTEGER DEFAULT 0,

    -- Interacciones (conversión)
    website_clicks              INTEGER DEFAULT 0,
    call_clicks                 INTEGER DEFAULT 0,
    direction_requests          INTEGER DEFAULT 0,

    created_at                  TIMESTAMPTZ DEFAULT NOW(),

    UNIQUE(location_id, date)
);

CREATE INDEX IF NOT EXISTS idx_metrics_location_date ON metrics_daily(location_id, date);
CREATE INDEX IF NOT EXISTS idx_metrics_date ON metrics_daily(date);

-- ============================================================
-- RESEÑAS
-- Histórico de reviews por ubicación
-- ============================================================
CREATE TABLE IF NOT EXISTS reviews (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    location_id         UUID NOT NULL REFERENCES locations(id) ON DELETE CASCADE,
    gbp_review_id       VARCHAR(255) NOT NULL,
    author_name         VARCHAR(255),
    rating              SMALLINT CHECK (rating BETWEEN 1 AND 5),
    comment             TEXT,
    reply               TEXT,
    reply_updated_at    TIMESTAMPTZ,
    review_date         TIMESTAMPTZ,
    created_at          TIMESTAMPTZ DEFAULT NOW(),
    updated_at          TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(location_id, gbp_review_id)
);

CREATE INDEX IF NOT EXISTS idx_reviews_location ON reviews(location_id);
CREATE INDEX IF NOT EXISTS idx_reviews_date ON reviews(review_date);

-- ============================================================
-- FUNCIÓN: actualizar updated_at automáticamente
-- ============================================================
CREATE OR REPLACE FUNCTION update_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_clients_updated_at
    BEFORE UPDATE ON clients
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER trg_projects_updated_at
    BEFORE UPDATE ON projects
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER trg_locations_updated_at
    BEFORE UPDATE ON locations
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER trg_reviews_updated_at
    BEFORE UPDATE ON reviews
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();

CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE puntos (
    id SERIAL PRIMARY KEY,
    nombre TEXT,
    descripcion TEXT,
    categoria TEXT,
    ubicacion GEOGRAPHY(POINT, 4326)
);

INSERT INTO puntos (nombre, descripcion, categoria, ubicacion)
VALUES 
('Parque Central', 'Centro de la ciudad', 'cultural', ST_SetSRID(ST_MakePoint(-90.5133, 14.6349), 4326)),
('Gasolinera Shell', 'Estación de servicio', 'servicio', ST_SetSRID(ST_MakePoint(-90.5200, 14.6300), 4326)),
('Lago Amatitlán', 'Lugar turístico', 'natural', ST_SetSRID(ST_MakePoint(-90.6000, 14.4770), 4326)),
('Centro Comercial', 'Zona de compras', 'comercial', ST_SetSRID(ST_MakePoint(-90.5100, 14.6200), 4326)),
('Hospital General', 'Atención médica', 'salud', ST_SetSRID(ST_MakePoint(-90.5300, 14.6400), 4326));



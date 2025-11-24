-- =============================================
-- 1. CREACIÓN DE LA BASE DE DATOS Y ESQUEMA
-- =============================================
USE MASTER
GO

CREATE DATABASE CatequesisDB;
GO

USE CatequesisDB;
GO

CREATE SCHEMA catequesis
GO

-- =============================================
-- 2. TABLAS
-- =============================================

-- Parroquia
CREATE TABLE catequesis.Parroquia (
    idParroquia INT IDENTITY(1,1) PRIMARY KEY,
    Nombre NVARCHAR(100) NOT NULL,
    Direccion NVARCHAR(200),
    Telefono VARCHAR(15),
    Email NVARCHAR(100)
);
CREATE INDEX IX_Parroquia_Nombre ON catequesis.Parroquia(Nombre);
GO

-- Usuario
CREATE TABLE catequesis.Usuario (
    idUsuario INT IDENTITY(1,1) PRIMARY KEY,
    Username NVARCHAR(50) NOT NULL UNIQUE,
    Password NVARCHAR(100) NOT NULL,
    TipoPerfil NVARCHAR(50) NOT NULL,
    idParroquia INT NOT NULL,
    CONSTRAINT FK_Usuario_Parroquia FOREIGN KEY (idParroquia)
        REFERENCES catequesis.Parroquia(idParroquia)
        ON DELETE NO ACTION
        ON UPDATE NO ACTION
);
GO

-- Representante
CREATE TABLE catequesis.Representante (
    idRepresentante INT IDENTITY(1,1) PRIMARY KEY,
    Nombres NVARCHAR(100) NOT NULL,
    Apellidos NVARCHAR(100) NOT NULL,
    Telefono VARCHAR(15),
    Correo NVARCHAR(100)
);
GO

-- Padrino
CREATE TABLE catequesis.Padrino (
    idPadrino INT IDENTITY(1,1) PRIMARY KEY,
    Nombres NVARCHAR(100) NOT NULL,
    Apellidos NVARCHAR(100) NOT NULL,
    Telefono VARCHAR(15),
    Direccion NVARCHAR(200)
);
GO

-- Nivel
CREATE TABLE catequesis.Nivel (
    idNivel INT IDENTITY(1,1) PRIMARY KEY,
    Nombre NVARCHAR(50) NOT NULL,
    Descripcion NVARCHAR(200),
    Orden INT NOT NULL
);
GO

-- Catequista
CREATE TABLE catequesis.Catequista (
    idCatequista INT IDENTITY(1,1) PRIMARY KEY,
    Nombres NVARCHAR(100) NOT NULL,
    Apellidos NVARCHAR(100) NOT NULL,
    Telefono VARCHAR(15),
    Tipo NVARCHAR(50)
);
GO

-- Grupo
CREATE TABLE catequesis.Grupo (
    idGrupo INT IDENTITY(1,1) PRIMARY KEY,
    Nombre NVARCHAR(100) NOT NULL,
    Periodo NVARCHAR(20) NOT NULL,
    idCatequista INT NOT NULL,
    idParroquia INT NOT NULL,
    idNivel INT NOT NULL,
    CONSTRAINT FK_Grupo_Catequista FOREIGN KEY (idCatequista)
        REFERENCES catequesis.Catequista(idCatequista),
    CONSTRAINT FK_Grupo_Parroquia FOREIGN KEY (idParroquia)
        REFERENCES catequesis.Parroquia(idParroquia)
        ON DELETE NO ACTION
        ON UPDATE NO ACTION,
    CONSTRAINT FK_Grupo_Nivel FOREIGN KEY (idNivel)
        REFERENCES catequesis.Nivel(idNivel)
);
CREATE INDEX IX_Grupo_Nombre ON catequesis.Grupo(Nombre);
GO

-- Catequizando
CREATE TABLE catequesis.Catequizando (
    idCatequizando INT IDENTITY(1,1) PRIMARY KEY,
    Nombres NVARCHAR(100) NOT NULL,
    Apellidos NVARCHAR(100) NOT NULL,
    FechaNacimiento DATE NOT NULL,
    DocumentoIdentidad NVARCHAR(20) NOT NULL UNIQUE,
    CasoEspecial NVARCHAR(100),
    idRepresentante INT NOT NULL,
    idPadrino INT NULL,
    CONSTRAINT FK_Catequizando_Representante FOREIGN KEY (idRepresentante)
        REFERENCES catequesis.Representante(idRepresentante),
    CONSTRAINT FK_Catequizando_Padrino FOREIGN KEY (idPadrino)
        REFERENCES catequesis.Padrino(idPadrino)
);
GO

-- DatosBautismo
CREATE TABLE catequesis.DatosBautismo (
    idDatosBautismo INT IDENTITY(1,1) PRIMARY KEY,
    Fecha DATE NOT NULL,
    Parroquia NVARCHAR(100) NOT NULL,
    idCatequizando INT NOT NULL,
    CONSTRAINT FK_DatosBautismo_Catequizando FOREIGN KEY (idCatequizando)
        REFERENCES catequesis.Catequizando(idCatequizando)
);
GO

-- Inscripcion
CREATE TABLE catequesis.Inscripcion (
    idInscripcion INT IDENTITY(1,1) PRIMARY KEY,
    FechaInscripcion DATE NOT NULL,
    PagoRealizado BIT NOT NULL DEFAULT 0,
    idCatequizando INT NOT NULL,
    idGrupo INT NOT NULL,
    CONSTRAINT FK_Inscripcion_Catequizando FOREIGN KEY (idCatequizando)
        REFERENCES catequesis.Catequizando(idCatequizando),
    CONSTRAINT FK_Inscripcion_Grupo FOREIGN KEY (idGrupo)
        REFERENCES catequesis.Grupo(idGrupo)
);
GO

-- Asistencia
CREATE TABLE catequesis.Asistencia (
    idAsistencia INT IDENTITY(1,1) PRIMARY KEY,
    Fecha DATE NOT NULL,
    AsistioClases BIT NOT NULL,
    idInscripcion INT NOT NULL,
    idNivel INT NOT NULL,
    CONSTRAINT FK_Asistencia_Inscripcion FOREIGN KEY (idInscripcion)
        REFERENCES catequesis.Inscripcion(idInscripcion),
    CONSTRAINT FK_Asistencia_Nivel FOREIGN KEY (idNivel)
        REFERENCES catequesis.Nivel(idNivel),
    CONSTRAINT CHK_Asistencia_Fecha CHECK (Fecha <= GETDATE())
);
GO

-- Certificado
CREATE TABLE catequesis.Certificado (
    idCertificado INT IDENTITY(1,1) PRIMARY KEY,
    FechaEmision DATE NOT NULL,
    Aprobado BIT NOT NULL,
    idCatequizando INT NOT NULL,
    idNivel INT NOT NULL,
    CONSTRAINT FK_Certificado_Catequizando FOREIGN KEY (idCatequizando)
        REFERENCES catequesis.Catequizando(idCatequizando),
    CONSTRAINT FK_Certificado_Nivel FOREIGN KEY (idNivel)
        REFERENCES catequesis.Nivel(idNivel)
);
GO

-- Sacramento
CREATE TABLE catequesis.Sacramento (
    idSacramento INT IDENTITY(1,1) PRIMARY KEY,
    Nombre NVARCHAR(100) NOT NULL,
    Descripcion NVARCHAR(200),
    idNivel INT NULL,
    CONSTRAINT FK_Sacramento_Nivel FOREIGN KEY (idNivel)
        REFERENCES catequesis.Nivel(idNivel)
);
GO

-- SacramentoCatequizando
CREATE TABLE catequesis.SacramentoCatequizando (
    idSacramentoCatequizando INT IDENTITY(1,1) PRIMARY KEY,
    idCatequizando INT NOT NULL,
    idSacramento INT NOT NULL,
    idPadrino INT NULL,
    Fecha DATE NOT NULL,
    Aprobado BIT NOT NULL,
    CONSTRAINT FK_SC_Catequizando FOREIGN KEY (idCatequizando)
        REFERENCES catequesis.Catequizando(idCatequizando),
    CONSTRAINT FK_SC_Sacramento FOREIGN KEY (idSacramento)
        REFERENCES catequesis.Sacramento(idSacramento),
    CONSTRAINT FK_SC_Padrino FOREIGN KEY (idPadrino)
        REFERENCES catequesis.Padrino(idPadrino)
);
GO

-- =============================================
-- 3. LOGIN Y USUARIOS
-- =============================================
CREATE LOGIN AdminCatequesis WITH PASSWORD = 'Admin123!';
CREATE LOGIN CatequistaLogin WITH PASSWORD = 'Catequista123!';

-- PARA AGREGAR POLICY Y EXPIRATION OFF QUE NOS FALTO
ALTER LOGIN [AdminCatequesis] WITH CHECK_POLICY = OFF, CHECK_EXPIRATION=OFF;
ALTER LOGIN [CatequistaLogin] WITH CHECK_POLICY = OFF, CHECK_EXPIRATION=OFF;

CREATE USER AdminUser FOR LOGIN AdminCatequesis;
CREATE USER CatequistaUser FOR LOGIN CatequistaLogin;


-- SE AGREGA AL LOGIN MAXIMOS PRIVILEGIOS PARA PODER MANEJAR TODO EL SERVIDOR 
-- AL CAMBIAR A SYSADMIN YA NO NECESITA POLICY Y EXPIRATION ADMINCATEQUISTA
ALTER SERVER ROLE [sysadmin] ADD MEMBER [AdminCatequesis]
GO

-- VERIFICA SI EL LOGIN ESTA DESHABILITADO
SELECT name, is_disabled 
FROM sys.sql_logins 
WHERE name = 'AdminCatequesis';


--PERMITE HABILITAR LOGINS
ALTER LOGIN [AdminCatequesis] ENABLE;

--CONCEDE PERMISOS DE CONEXION A LA BASE DE DATOS DESDE CUALQUIER APLICACION 
GRANT CONNECT SQL TO [AdminCatequesis]

--VERIFICAR SCHEMAS EXISTENTES EN LA RAMA
SELECT name FROM sys.schemas;

-- PERMISOS DE CRUD Y ASIGNACION DEL ROLE OWNER AL USUARIO
ALTER ROLE db_owner ADD MEMBER AdminUser;
GRANT SELECT, INSERT, UPDATE, DELETE ON SCHEMA::catequesis TO CatequistaUser;
GO

-- =============================================
-- 4. PROCEDIMIENTOS, TRIGGERS, CURSORES Y FUNCIONES
-- =============================================

-- Actualizar pago
CREATE PROCEDURE catequesis.ActualizarPago
    @idInscripcion INT,
    @PagoRealizado BIT
AS
BEGIN
    UPDATE catequesis.Inscripcion
    SET PagoRealizado = @PagoRealizado
    WHERE idInscripcion = @idInscripcion;
END
GO

-- Trigger certificado automático
CREATE TRIGGER catequesis.trg_AutoCertificado
ON catequesis.Inscripcion
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF UPDATE(PagoRealizado)
    BEGIN
        INSERT INTO catequesis.Certificado (FechaEmision, Aprobado, idCatequizando, idNivel)
        SELECT GETDATE(), 0, i.idCatequizando, g.idNivel
        FROM inserted i
        INNER JOIN catequesis.Grupo g ON i.idGrupo = g.idGrupo
        WHERE i.PagoRealizado = 1;
    END
END
GO

-- Cursor catequizandos pendientes
DECLARE @idCatequizando INT, @Nombre NVARCHAR(100), @Apellido NVARCHAR(100);
DECLARE CursorPendientes CURSOR FOR
SELECT c.idCatequizando, c.Nombres, c.Apellidos
FROM catequesis.Catequizando c
INNER JOIN catequesis.SacramentoCatequizando sc ON c.idCatequizando = sc.idCatequizando
WHERE sc.Aprobado = 0;

OPEN CursorPendientes;
FETCH NEXT FROM CursorPendientes INTO @idCatequizando, @Nombre, @Apellido;
WHILE @@FETCH_STATUS = 0
BEGIN
    PRINT 'Pendiente sacramento: ' + @Nombre + ' ' + @Apellido;
    FETCH NEXT FROM CursorPendientes INTO @idCatequizando, @Nombre, @Apellido;
END
CLOSE CursorPendientes;
DEALLOCATE CursorPendientes;
GO

-- Función calcular edad
CREATE FUNCTION catequesis.fn_EdadCatequizando(@FechaNacimiento DATE)
RETURNS INT
AS
BEGIN
    RETURN DATEDIFF(YEAR, @FechaNacimiento, GETDATE());
END
GO

-- =============================================
-- 5. DATOS DE EJEMPLO COMPLETOS
-- =============================================

-- Parroquias
INSERT INTO catequesis.Parroquia (Nombre, Direccion, Telefono, Email)
VALUES ('Parroquia San José', 'Av. Quito 123', '0991234567', 'san_jose@example.com'),
       ('Parroquia La Merced', 'Calle Sucre 456', '0997654321', 'lamerced@example.com');

-- Usuarios
INSERT INTO catequesis.Usuario (Username, Password, TipoPerfil, idParroquia)
VALUES ('admin1', 'pass123', 'Administrador', 1),
       ('catequista1', 'pass123', 'Catequista', 2);

-- Representantes
INSERT INTO catequesis.Representante (Nombres, Apellidos, Telefono, Correo)
VALUES ('Juan', 'Pérez', '0991111111', 'juanp@gmail.com'),
       ('María', 'Gómez', '0992222222', 'mariag@gmail.com');

-- Padrinos
INSERT INTO catequesis.Padrino (Nombres, Apellidos, Telefono, Direccion)
VALUES ('Carlos', 'Lopez', '0993333333', 'Av. Las Flores 45'),
       ('Ana', 'Martínez', '0994444444', 'Calle Larga 89');

-- Niveles
INSERT INTO catequesis.Nivel (Nombre, Descripcion, Orden)
VALUES ('Nivel Inicial', 'Introducción a la catequesis', 1),
       ('Nivel Intermedio', 'Catequesis intermedia', 2),
       ('Nivel Avanzado', 'Catequesis avanzada', 3);

-- Catequistas
INSERT INTO catequesis.Catequista (Nombres, Apellidos, Telefono, Tipo)
VALUES ('Luis', 'Ramírez', '0995555555', 'Principal'),
       ('Sofia', 'Torres', '0996666666', 'Asistente');

-- Grupos
INSERT INTO catequesis.Grupo (Nombre, Periodo, idCatequista, idParroquia, idNivel)
VALUES ('Grupo 1', '2025-1', 1, 1, 1),
       ('Grupo 2', '2025-1', 2, 2, 2);

-- Catequizandos
INSERT INTO catequesis.Catequizando (Nombres, Apellidos, FechaNacimiento, DocumentoIdentidad, CasoEspecial, idRepresentante, idPadrino)
VALUES ('Pedro', 'Alvarez', '2015-03-10', '1234567890', NULL, 1, 1),
       ('Lucia', 'Vargas', '2014-06-22', '0987654321', 'Alergia', 2, 2);

-- Datos Bautismo
INSERT INTO catequesis.DatosBautismo (Fecha, Parroquia, idCatequizando)
VALUES ('2015-04-01', 'Parroquia San José', 1),
       ('2014-07-01', 'Parroquia La Merced', 2);

-- Inscripcion
INSERT INTO catequesis.Inscripcion (FechaInscripcion, PagoRealizado, idCatequizando, idGrupo)
VALUES ('2025-01-10', 1, 1, 1),
       ('2025-01-12', 0, 2, 2);

-- Asistencia
INSERT INTO catequesis.Asistencia (Fecha, AsistioClases, idInscripcion, idNivel)
VALUES ('2025-02-01', 1, 1, 1),
       ('2025-02-01', 0, 2, 2);

-- Certificado
INSERT INTO catequesis.Certificado (FechaEmision, Aprobado, idCatequizando, idNivel)
VALUES ('2025-03-01', 1, 1, 1),
       ('2025-03-01', 0, 2, 2);

-- Sacramento
INSERT INTO catequesis.Sacramento (Nombre, Descripcion, idNivel)
VALUES ('Bautismo', 'Sacramento inicial', 1),
       ('Comunión', 'Sacramento intermedio', 2);

-- SacramentoCatequizando
INSERT INTO catequesis.SacramentoCatequizando (idCatequizando, idSacramento, idPadrino, Fecha, Aprobado)
VALUES (1, 1, 1, '2015-04-01', 1),
       (2, 2, 2, '2014-07-01', 0);

-- =============================================
-- 6. CONSULTAS DE PRUEBA
-- =============================================
SELECT c.Nombres AS Catequizando, c.Apellidos AS ApellidoCatequizando,
       r.Nombres AS Representante, r.Apellidos AS ApellidoRepresentante,
       p.Nombres AS Padrino, p.Apellidos AS ApellidoPadrino
FROM catequesis.Catequizando c
LEFT JOIN catequesis.Representante r ON c.idRepresentante = r.idRepresentante
LEFT JOIN catequesis.Padrino p ON c.idPadrino = p.idPadrino;
GO

SELECT Nombres, Apellidos, dbo.fn_EdadCatequizando(FechaNacimiento) AS Edad
FROM catequesis.Catequizando;
GO

SELECT c.Nombres, c.Apellidos,
       CASE WHEN i.PagoRealizado = 1 THEN 'Pagado' ELSE 'Pendiente' END AS EstadoPago
FROM catequesis.Inscripcion i
INNER JOIN catequesis.Catequizando c ON i.idCatequizando = c.idCatequizando;
GO



SELECT name, type_desc FROM sys.database_principals;

-- Importante para el CRUD en un SCHEMA con logins y usuarios de diferente nombre
GRANT EXECUTE ON SCHEMA::catequesis TO CatequistaUser;
GO
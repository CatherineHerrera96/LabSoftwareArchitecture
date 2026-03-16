# Laboratorio 1 – Diseño Arquitectónico  
Curso: Arquitectura de Software  

## Full Name
Jenny Catherine Herrera Garzón  

---

## Graphical Representation of the System Structure

### 1. General Structure

The system consists of three main components:

- Web UI `<<Client>>`
- Monolito Flask `<<Service>>`
- MySQL Database `<<Database>>`

The client communicates with the monolith using HTTP, and the monolith accesses the database using MySQL.

![General Structure](resources/estructura_general.pdf)

---

### 2. Internal Layered Structure (Monolith)

The monolith follows a layered architecture:

- **Controllers** handle incoming HTTP requests.
- **Services** contain the business logic.
- **Repositories** manage data access.
- **Models/ORM** define entity mapping to database tables.

The internal flow follows:

Controllers → Services → Repositories → Database

![Layered Structure](resources/estructura_capas.png)

---

## Description of Five Identified System Properties

### 1) Modifiability

The system is easier to modify because responsibilities are separated into layers. Changes in the presentation layer or business logic do not necessarily require changes in the data access layer, reducing the impact of modifications.

---

### 2) Portability

The system is portable because it is containerized using Docker. It can run on any machine with Docker installed without requiring manual installation of Python or MySQL.

---

### 3) Deployability

Deployment is simple and repeatable using Docker Compose. Both the application and the database can be started with a single command, reducing configuration errors.

---

### 4) Testability

The system can be tested directly through the web interface and validated by checking data persistence in the database. The layered structure also helps isolate issues in specific parts of the system.

---

### 5) Scalability

The system can scale by replicating the monolith container. However, the centralized database may become a bottleneck as demand increases.
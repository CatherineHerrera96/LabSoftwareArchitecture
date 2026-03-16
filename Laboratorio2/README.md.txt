# Laboratorio 2 – Component and Connector View  
Course: Software Architecture  

## Full Name
Jenny Catherine Herrera Garzón  

---

## Graphical Representation of the System Structure

### 1. Component-and-Connector View

The system consists of four main components:

- Client `<<Client>>`
- GraphQL Service `<<Service>>` (Component-2)
- MongoDB Database `<<Database>>` (Component-1)
- Flask Service `<<Service>>` (Component-4)
- MySQL Database `<<Database>>` (Component-3)

The system is organized into two independent flows:

---

### Flow 1: REST + MySQL

In this flow, the client communicates with the Flask service using HTTP REST.  
The Flask service processes requests and interacts with the MySQL database using SQL.

Client → HTTP/REST → Flask Service → MySQL

---

### Flow 2: GraphQL + MongoDB

In this flow, the client communicates with the GraphQL service using HTTP and GraphQL.  
The GraphQL service processes queries and mutations and interacts with MongoDB.

Client → HTTP/GraphQL → GraphQL Service → MongoDB

---

### Connectors

The system includes the following connectors:

- HTTP / REST `<<HTTP>> :8001`
- HTTP / GraphQL `<<HTTP>> :8000`
- MySQL Protocol `<<MySQL>> :3306`
- MongoDB Protocol `<<MongoDB>> :27017`

---

![Component and Connector View](resources/Component-and-ConnectorView.pdf)

---

## Description of Identified Components

### GraphQL Service `<<Service>>`

This component exposes a GraphQL API that allows clients to create and retrieve items. It processes GraphQL queries and mutations and interacts with MongoDB to store and retrieve documents.

---

### MongoDB `<<Database>>`

MongoDB is a NoSQL database used to store items as documents in a collection. The GraphQL service communicates with this database using the MongoDB driver.

---

### Flask Service `<<Service>>`

This component provides a REST API that allows clients to create and retrieve items using HTTP requests. The service processes the requests and performs SQL operations on the MySQL database.

---

### MySQL `<<Database>>`

MySQL is a relational database used to store structured data in tables. The Flask service communicates with MySQL using SQL queries.

---

## Description of Identified Connectors

### HTTP / REST Connector

This connector enables communication between the client and the Flask service. The client sends HTTP requests such as POST and GET to create and retrieve items.

---

### MySQL Connector

This connector represents the communication between the Flask service and the MySQL database. The service executes SQL queries to insert and retrieve data.

---

### GraphQL Connector

This connector allows the client to interact with the GraphQL service through HTTP requests containing GraphQL queries and mutations.

---

### MongoDB Connector

This connector represents the interaction between the GraphQL service and the MongoDB database using the MongoDB driver to store and retrieve documents.
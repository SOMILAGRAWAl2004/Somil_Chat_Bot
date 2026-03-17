# Project: E-Commerce Spring Boot Full-Stack Backend

## Overview
A production-ready, full-featured e-commerce backend system built with Spring Boot.

- **Repository:** [E-Com-SpringBoot-FullStack](https://github.com/SOMILAGRAWAl2004/E-Com-SpringBoot-FullStack)
- **Language:** Java 17
- **Framework:** Spring Boot 3.5.4
- **Database:** PostgreSQL
- **Status:** Active Development (Last updated Feb 2026)
- **Author:** Somil Agrawal

---

## Architecture

The application follows a strict layered architecture:

```
Controller Layer  →  Handles HTTP Requests & Routing
Service Layer     →  Business Logic (interfaces + implementations)
Repository Layer  →  Data Access via Spring Data JPA
Model Layer       →  JPA Entity Definitions
```

---

## Core Features Built

### Authentication & Security
- JWT (JSON Web Token) based stateless authentication
- Role-Based Access Control: Admin and User roles
- Cookie-based session management
- Spring Security integration
- Encrypted password storage

### Product Management
- Full CRUD for products
- Product categorization and filtering
- Product image upload and retrieval
- Price management

### Category Management
- Category CRUD operations
- Category-based product filtering

### Shopping Cart
- Add, remove, update cart items
- User-specific cart management
- Total cart value calculation

### Order Management
- Create and track orders
- Order status updates (Admin)
- Order history retrieval per user

### User Address Management
- Multiple billing/shipping addresses per user
- Address CRUD operations

### File Management
- Product image upload
- File storage and retrieval

### API Documentation
- Swagger/Springfox integration
- Interactive Swagger UI at `/swagger-ui.html`

### Global Exception Handling
- Custom exception classes (`APIException`, `ResourceNotFoundException`)
- Centralized `MyGlobalExceptionHandler`
- Consistent JSON error responses

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | Spring Boot 3.5.4 |
| Language | Java 17 |
| Database | PostgreSQL (MySQL as alternative) |
| ORM | JPA / Hibernate |
| Security | Spring Security + JWT |
| API Docs | Swagger (Springfox) |
| Build Tool | Maven |
| Testing | JUnit 5, Spring Boot Test |

---

## Key API Endpoints

### Auth
- `POST /api/auth/register` — Register new user
- `POST /api/auth/login` — Login and receive JWT
- `POST /api/auth/logout` — Logout

### Products
- `GET /api/products` — List all (paginated, sorted)
- `GET /api/products/{id}` — Get by ID
- `POST /api/products` — Create (Admin only)
- `PUT /api/products/{id}` — Update (Admin only)
- `DELETE /api/products/{id}` — Delete (Admin only)

### Cart
- `GET /api/cart` — Get user cart
- `POST /api/cart/add` — Add item
- `PUT /api/cart/update/{itemId}` — Update quantity
- `DELETE /api/cart/remove/{itemId}` — Remove item

### Orders
- `POST /api/orders` — Place order
- `GET /api/orders` — Get user orders
- `PUT /api/orders/{id}/status` — Update status (Admin)

### Addresses
- `GET /api/addresses` — Get user addresses
- `POST /api/addresses` — Add address
- `PUT /api/addresses/{id}` — Update address
- `DELETE /api/addresses/{id}` — Delete address

---

## Project Structure

```
sb-ecom/
├── config/        → AppConfig, AppConstants, SwaggerConfig
├── controller/    → Auth, Cart, Category, Order, Product, Address controllers
├── service/       → Interfaces + ServiceImpl classes
├── repositories/  → JPA Repositories for all entities
├── model/         → User, Product, Category, Cart, Order, Payment entities
├── payload/       → DTOs (AddressDTO, CartDTO, APIResponse, etc.)
├── security/      → JWT utilities and filters
├── exceptions/    → Custom exceptions + Global handler
└── util/          → Helper utilities
```

---

## Upcoming Features
- Stripe / Razorpay payment gateway integration
- Admin dashboard with analytics
- Product reviews and ratings
- Wishlist functionality
- Email and SMS notifications
- Docker containerization
- CI/CD pipeline
- Redis caching for performance
- React frontend integration
- Multi-language support

---

## Skills Demonstrated
- Spring Boot 3.x development
- REST API design (CRUD, pagination, filtering)
- JWT authentication and Spring Security
- JPA/Hibernate ORM with PostgreSQL
- Layered software architecture
- Exception handling and API consistency
- Maven build management
- Swagger API documentation
- Writing production-quality Java code

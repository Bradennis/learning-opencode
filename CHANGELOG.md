# Changelog

All notable, user-facing changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Product inventory API with `GET /products/`, `GET /products/{id}`, and `POST /products/` endpoints.
- Clean Architecture layering: routers → services → repositories → ORM models.
- SQLite database with seed data (5 sample products).
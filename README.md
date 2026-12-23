# Multi-Tenant B2B CRM with AI

A full-stack, multi-tenant Customer Relationship Management (CRM) platform built for B2B agencies and sales teams. It enforces strict organization-level data isolation and integrates AI to automate meeting note analysis.

## Tech Stack

- **Backend:** Django, Django REST Framework (DRF), SimpleJWT, `django-cors-headers`
- **Database:** MongoDB (via `django-mongodb-backend`)
- **Frontend:** React (Vite + TypeScript), Axios, TanStack Query
- **AI:** OpenAI / LLM API (synchronous meeting transcript analysis)

## Core Architecture

- **`core`**: Multi-tenant foundation (`Tenant` and abstract `TenantAwareModel` for row-level data isolation).
- **`users`**: Custom `SystemUser` model, JWT authentication, and Role-Based Access Control (Admin, Manager, Rep).
- **`sales`**: Lead management, Lead-to-Deal conversion, Accounts, Contacts, and Deal pipeline stages.
- **`interactions`**: Unified Activity timeline (calls, emails, notes) and AI meeting transcript analysis.

## Local Setup

### Prerequisites

- Python 3.10+
- Node.js 18+
- MongoDB Community Server running locally on port `27017`

### Backend Setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

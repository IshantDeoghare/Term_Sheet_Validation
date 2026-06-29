# AI-Powered Automated Term Sheet Validation System

Enterprise-grade proof-of-concept for a premium financial SaaS platform.

## Architecture

- Frontend: React + TypeScript + Vite + TailwindCSS + ShadCN UI + Framer Motion
- Backend: FastAPI + Python 3.12+ + PostgreSQL + JWT auth
- AI: Google Gemini API for structured JSON extraction
- OCR: PaddleOCR + OpenCV for scanned documents
- Document processing: PyMuPDF, pdfplumber, python-docx, Pillow
- Validation: pandas + openpyxl + RapidFuzz

## Project Layout

- `backend/` — FastAPI services, domain layers, OCR, Gemini client, validation pipeline
- `frontend/` — React app, premium dashboard UI, page modules, reusable components
- `docker-compose.yml` — Local orchestration for backend, frontend dev, and PostgreSQL
- `.env.example` — Environment reference values

## Next Steps

1. Install dependencies for frontend and backend
2. Implement authentication and core upload pipeline
3. Add UI routing, analytics cards, and validation report pages

> This first module establishes the enterprise folder structure and core skeleton.

# Architecture Context

## Stack

| Layer             | Technology                     | Role                                                                |
| ----------------- | ------------------------------ | ------------------------------------------------------------------- |
| Runtime           | Node.js 22 LTS                 | JavaScript runtime for local development and build tooling          |
| Framework         | React 19 + Vite                | Component-based frontend framework with fast development experience |
| Language          | JavaScript (ES2023)            | Frontend application development                                    |
| Routing           | React Router v7                | Client-side routing and navigation                                  |
| Styling           | Tailwind CSS v4                | Utility-first responsive styling                                    |
| UI Components     | Shadcn/UI + Radix UI           | Accessible and reusable UI components                               |
| Icons             | Lucide React                   | Modern icon library                                                 |
| HTTP Client       | Axios                          | Communication with the DilliBites AI Backend                        |
| State Management  | Zustand                        | Lightweight global state management                                 |
| Forms             | React Hook Form                | Form state management and validation                                |
| Notifications     | Sonner                         | Toast notifications and user feedback                               |
| Data Fetching     | TanStack Query                 | Server state management, caching, and API synchronization           |
| API Documentation | Swagger (Backend)              | Backend API reference during development                            |
| Testing           | Vitest + React Testing Library | Component and integration testing                                   |
| Code Quality      | ESLint + Prettier              | Linting and code formatting                                         |

---

# System Boundaries

* `pages/` — Owns application screens and route-level UI.
* `components/` — Reusable presentation components shared across pages.
* `layouts/` — Application layouts, navigation, and page wrappers.
* `features/` — Business-specific UI modules such as vendors, reviews, recommendations, and search.
* `services/` — Handles all communication with the DilliBites AI Backend using Axios.
* `store/` — Global application state using Zustand.
* `hooks/` — Reusable custom React hooks.
* `context/` — React Context providers for application-wide concerns.
* `routes/` — Centralized route configuration.
* `utils/` — Shared helper functions, constants, formatters, and utility methods.
* `assets/` — Static assets including images, icons, and fonts.
* `styles/` — Global styles and Tailwind configuration.

---

# Storage Model

* **Backend APIs**: Source of truth for vendors, reviews, categories, locations, ratings, and AI-powered responses.
* **Browser Memory (React State)**: Stores temporary UI state, modal state, selected filters, and current user interactions.
* **TanStack Query Cache**: Caches API responses to reduce unnecessary network requests.
* **Local Storage (Optional)**: Stores UI preferences such as theme, recently selected filters, or search history.
* **Environment Configuration**: Stores backend base URL and application configuration for different environments.

The frontend does **not** store business data permanently. PostgreSQL remains the single source of truth through the backend.

---

# External Dependencies

## DilliBites AI Backend

Responsible for:

* Vendor Management
* Review Management
* Categories
* Locations
* Ratings
* Business Validation
* AI Service Integration

The frontend communicates **only** with the backend.

---

## DilliBites AI Service

The frontend never communicates directly with the AI Service.

AI-powered capabilities such as:

* Recommendations
* Review Summaries
* Sentiment Analysis
* Similar Vendors
* Trending Foods
* Natural Language Search

are accessed indirectly through backend APIs.

---

# Request Flow

## Standard Business Flow

```text
React Component
        │
        ▼
Feature Hook
        │
        ▼
Axios Service
        │
        ▼
DilliBites AI Backend
        │
        ▼
PostgreSQL
        │
        ▼
Backend Response
        │
        ▼
TanStack Query
        │
        ▼
React Component
```

---

## AI Recommendation Flow

```text
React Component
        │
        ▼
Recommendation Feature
        │
        ▼
Axios Service
        │
        ▼
DilliBites AI Backend
        │
        ▼
DilliBites AI Service
        │
AI Recommendation
        │
        ▼
Backend
        │
        ▼
Axios
        │
        ▼
React UI
```

The frontend remains completely unaware of the AI implementation.

---

# State Management Model

## Global State (Zustand)

Store only application-wide state:

* Selected location
* Selected category
* Search preferences
* Theme
* Global loading indicators
* Notification state

---

## Server State (TanStack Query)

Manage:

* Vendors
* Reviews
* Categories
* Locations
* Recommendations
* Trending vendors
* Trending foods
* Similar vendors
* Review summaries

Never duplicate server state inside Zustand.

---

## Local Component State

Use React state for:

* Form inputs
* Modal visibility
* Dropdown selections
* Temporary UI interactions
* Animation state

---

# Navigation Structure

```text
/
├── Home
├── Vendors
│     └── Vendor Details
├── Recommendations
├── Search
├── Trending
└── Not Found
```

---

# Auth and Access Model

* The workshop MVP does not include user authentication.
* All backend APIs are publicly accessible for demonstration purposes.
* The frontend never stores backend credentials or AI Service API keys.
* Backend API configuration is loaded through environment variables.
* The frontend must never communicate directly with the AI Service.

---

# Component Responsibilities

## Pages

Responsible for:

* Route composition
* Data fetching
* Page-level layouts

Must not contain reusable business UI.

---

## Components

Responsible for:

* Rendering UI
* Receiving props
* User interaction

Must remain presentation-focused.

---

## Feature Modules

Responsible for:

* Vendor workflows
* Recommendation workflows
* Review workflows
* Search workflows

Feature modules coordinate components, hooks, and services.

---

## Services

Responsible for:

* Backend API communication
* Request configuration
* Response normalization
* Error handling

Services must never contain UI logic.

---

# Invariants

1. The frontend must communicate exclusively with the DilliBites AI Backend; it must never call the AI Service directly.
2. All business data originates from backend APIs; the frontend must not implement business rules or database logic.
3. AI-powered features (recommendations, summaries, sentiment, trending, semantic search) are displayed exactly as returned by the backend and must not be recalculated or interpreted on the client.
4. Components must remain presentation-focused; business workflows belong in feature modules and custom hooks.
5. Server state must be managed through TanStack Query, while UI state must be managed through React state or Zustand. The same data must not exist in multiple state stores.
6. All API communication must pass through the centralized `services/` layer using Axios.
7. Shared UI components must remain reusable and independent of specific business features.
8. Every page must gracefully handle loading, empty, success, and error states.
9. The application must remain fully responsive across desktop, tablet, and mobile screen sizes.
10. The frontend must remain independently deployable without requiring changes to the backend or AI Service contracts.

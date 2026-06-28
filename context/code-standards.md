# Code Standards

## General

* Follow Feature-Based Architecture with clear separation between pages, features, components, services, hooks, and state management.
* Every module must have a single responsibility.
* Keep components small, reusable, and presentation-focused.
* Keep business workflows inside feature modules and custom hooks.
* Never duplicate backend business logic in the frontend.
* Never duplicate AI functionality in the frontend.
* Prefer composition over deeply nested component hierarchies.
* Build reusable UI before creating feature-specific components.
* Fix root causes instead of introducing UI workarounds.
* Every page must gracefully handle loading, empty, success, and error states.
* The frontend must remain independent of backend implementation details.
* Never hardcode API URLs, configuration values, or environment-specific information.

---

# JavaScript

* Use modern ECMAScript (ES2023) syntax.
* Use ES Modules (`import` / `export`) exclusively.
* Prefer `const` over `let`; never use `var`.
* Use arrow functions for React components and callbacks.
* Prefer async/await over promise chaining.
* Use optional chaining (`?.`) and nullish coalescing (`??`) where appropriate.
* Avoid deeply nested conditional rendering.
* Prefer descriptive variable and function names.
* Extract reusable logic into custom hooks instead of utility duplication.
* Keep utility functions pure and side-effect free.

---

# React

* Build the application using React 19 functional components.
* Use hooks instead of class components.
* Keep pages responsible only for composing feature modules.
* Keep components responsible only for rendering UI.
* Keep business workflows inside feature hooks.
* Use React state only for local UI interactions.
* Avoid unnecessary re-renders.
* Memoize expensive computations only when necessary.
* Keep component props minimal and explicit.
* Prefer controlled form components.
* Avoid prop drilling by using context or Zustand where appropriate.

---

# Routing

* Use React Router for all application navigation.
* Keep route definitions centralized.
* Pages should correspond to top-level routes.
* Avoid business logic inside route definitions.
* Route guards should remain independent of page components.
* Use lazy loading for route-level pages when appropriate.

---

# Styling

* Use Tailwind CSS v4 for all styling.
* Use utility classes instead of custom CSS whenever possible.
* Use Shadcn/UI components as the default design system.
* Extend Shadcn components instead of modifying library code.
* Avoid inline styles unless absolutely necessary.
* Follow the design tokens defined in `ui-context.md`.
* Use consistent spacing, typography, and responsive breakpoints.
* Build all layouts mobile-first.
* Keep component styling reusable and consistent.

---

# Components

* Components must remain presentation-focused.
* Components must never call backend APIs directly.
* Components must never access Zustand stores directly unless they own global UI behavior.
* Components receive data through props or feature hooks.
* Avoid feature-specific logic inside shared UI components.
* Keep components reusable across multiple pages.
* One component should solve one UI problem.
* Prefer composition over inheritance.

---

# Feature Modules

* Every business capability belongs inside a feature module.
* Feature modules coordinate:

  * Components
  * Hooks
  * Services
  * Validation
* Features should remain independent of each other.
* Feature modules should expose clean public APIs.
* Do not access unrelated feature state directly.

---

# API Integration

* Use Axios for all backend communication.
* All HTTP requests must go through the centralized `services/` layer.
* Never call backend APIs directly inside components.
* Backend URLs must come from environment variables.
* Normalize backend responses inside the service layer.
* Handle API errors centrally where possible.
* Validate API responses before updating UI state.
* Configure request timeouts.
* Never expose backend implementation details to UI components.

---

# AI Integration

* The frontend must never communicate directly with the DilliBites AI Service.
* All AI-powered functionality must be consumed through backend APIs.
* Never implement recommendation algorithms in the frontend.
* Never implement prompt engineering.
* Never generate embeddings.
* Never perform Retrieval-Augmented Generation (RAG).
* Never communicate with Groq or Ollama.
* Never interpret AI responses beyond presentation.
* Display AI-generated content exactly as returned by the backend.
* AI loading states should be visually distinguishable from standard CRUD operations.

---

# State Management

## React State

Use React state for:

* Forms
* Dialogs
* Tabs
* Dropdowns
* Temporary UI interactions
* Local component state

Never store server data in React state unless it is component-local.

---

## Zustand

Use Zustand only for application-wide UI state:

* Theme
* Selected filters
* Search preferences
* Sidebar state
* Global loading indicators
* Notification preferences

Do not store backend resources in Zustand.

---

## TanStack Query

Use TanStack Query for:

* Vendors
* Reviews
* Categories
* Locations
* Recommendations
* Trending vendors
* Trending foods
* Similar vendors
* AI-generated summaries

Never duplicate server state inside React state or Zustand.

---

# Forms

* Use React Hook Form for all forms.
* Keep validation independent of presentation.
* Validate user input before sending API requests.
* Display validation errors inline.
* Disable submit buttons during submission.
* Reset forms only after successful operations.

---

# Error Handling

* Display user-friendly error messages.
* Never expose backend or AI Service errors directly.
* Display consistent toast notifications.
* Provide retry actions for failed AI requests.
* Keep CRUD functionality available when AI features fail.
* Use dedicated empty-state and error-state components.
* Log frontend errors where appropriate.

---

# Loading States

* Every asynchronous operation must display a loading state.
* Use skeleton loaders for page-level content.
* Use button loading indicators for actions.
* Display separate loading indicators for AI-powered operations.
* Avoid blocking the entire UI unless necessary.

---

# Naming Conventions

* Use `camelCase` for variables and functions.
* Use `PascalCase` for React components.
* Use `UPPER_SNAKE_CASE` for constants.
* Use `kebab-case` for route URLs.
* Use lowercase filenames with feature-based naming where appropriate.
* Name hooks using the `use` prefix.
* Name feature services after business capabilities.

Examples:

* `VendorCard.jsx`
* `RecommendationPanel.jsx`
* `useRecommendations.js`
* `vendor.service.js`
* `review.service.js`

---

# File Organization

* `pages/` — Route-level screens.
* `layouts/` — Shared application layouts and navigation.
* `features/` — Business-specific modules such as vendors, reviews, recommendations, and search.
* `components/` — Reusable UI components shared across features.
* `services/` — Axios API clients and backend communication.
* `hooks/` — Reusable custom React hooks.
* `store/` — Zustand stores for global UI state.
* `context/` — React Context providers.
* `routes/` — Centralized routing configuration.
* `utils/` — Shared helper functions and constants.
* `assets/` — Images, icons, fonts, and static resources.
* `styles/` — Global styles and Tailwind configuration.
* `tests/` — Component, feature, and integration tests.

---

# Performance

* Use TanStack Query caching for server data.
* Avoid unnecessary API calls.
* Lazy-load route-level pages.
* Optimize component rendering.
* Keep bundle size small.
* Memoize only when measurable performance improvements exist.
* Debounce search inputs where appropriate.
* Avoid unnecessary global state updates.

---

# Accessibility

* Use semantic HTML elements.
* Ensure keyboard navigation for interactive components.
* Provide accessible labels for form controls.
* Maintain sufficient color contrast.
* Support screen readers through appropriate ARIA attributes.
* Preserve visible focus indicators.
* Ensure responsive layouts remain usable on all screen sizes.

---

# Security

* Never expose backend URLs or secrets directly in source code.
* Store configuration using environment variables.
* Never store API keys in the frontend.
* Sanitize user-generated content before rendering if required by the backend contract.
* Validate user input before submission.
* Escape dynamic content where appropriate.
* The frontend must communicate only with the DilliBites AI Backend.

---

# Testing

* Every feature module should have component tests.
* Shared components should be independently testable.
* Mock backend API responses during testing.
* Test loading, empty, success, and error states.
* Test responsive layouts where practical.
* Test routing behavior.
* Test form validation independently.
* Test AI-powered UI using mocked backend responses rather than direct AI interactions.

---

# Responsive Design

* Mobile-first development is mandatory.
* Support mobile, tablet, laptop, and desktop breakpoints.
* Avoid fixed-width layouts.
* Components should adapt gracefully to varying screen sizes.
* Navigation should remain usable across all device types.
* Tables and cards should remain readable on smaller screens.

---

# UI Consistency

* Reuse shared components before creating new ones.
* Follow the spacing, typography, and color system defined in `ui-context.md`.
* Use consistent iconography throughout the application.
* Keep animations subtle and purposeful.
* Ensure AI-generated content is visually distinguishable from user-generated content where appropriate.
* Maintain consistent interaction patterns across all pages and features.

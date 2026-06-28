# AI Workflow Rules

## Approach

Develop the DilliBites AI Frontend using a feature-driven, specification-based workflow where every feature is implemented independently according to the project context (`project-overview.md`, `architecture.md`, `code-standards.md`, `ui-context.md`, `api-spec.md`, and `progress-tracker.md`).

The frontend is responsible for presenting business data and AI-generated insights through an intuitive user interface. It **must never implement business logic or AI logic**. All business operations are delegated to the DilliBites AI Backend, which in turn communicates with the DilliBites AI Service.

Every frontend interaction must follow one of the following workflows.

### Business Data Flow

**User Interaction → Component → Feature Hook → Backend API → Backend Response → UI State → Screen Update**

### AI Feature Flow

**User Interaction → Component → Feature Hook → Backend API → Backend → DilliBites AI Service → Backend Response → UI Rendering**

The frontend must remain completely unaware of the internal AI implementation, including Retrieval-Augmented Generation (RAG), prompt engineering, vector databases, embeddings, Groq, or Ollama.

---

# Scoping Rules

* Work on one user-facing feature at a time.
* Implement one page or one feature module per implementation unit.
* Keep routing, UI components, API services, and state management independent.
* Build and verify each page end-to-end before implementing the next feature.
* Keep presentation components reusable.
* Separate UI state from server state.
* Never combine unrelated business features in the same implementation step.
* Treat AI-powered UI as standard API responses from the backend.

---

# When to Split Work

Split an implementation step if it combines:

* Multiple unrelated pages.
* Routing and feature implementation.
* UI component development and API integration.
* Global state management and feature-specific state.
* Multiple backend resources.
* Multiple AI-powered screens.
* Layout development and business features.
* Features spanning unrelated architecture boundaries.

If a feature cannot be verified visually and functionally within a single user flow, the scope is too broad and should be divided.

---

# Handling Missing Requirements

* Never invent business rules that are not defined by the backend APIs.
* Never infer AI behavior beyond what is returned by the backend.
* Do not assume backend response fields that are not documented.
* Resolve ambiguous UI behavior through `ui-context.md` before implementation.
* Record unanswered implementation questions inside `progress-tracker.md`.
* Treat backend APIs as the single source of truth.
* If the backend API contract changes, update the frontend documentation before implementation.

---

# Protected Files

Do not modify the following unless explicitly instructed:

* `services/api.js` (or equivalent centralized API client)
* `routes/`
* `ui-context.md`
* `architecture.md`
* `code-standards.md`
* Shared design system components
* Third-party libraries

---

# Keeping Docs in Sync

Update the relevant context file whenever implementation changes:

* Page structure.
* Navigation hierarchy.
* Shared UI components.
* API consumption patterns.
* State management strategy.
* Backend API integration.
* Feature scope.
* User workflows.
* Responsive behavior.

Every completed feature must be reflected in `progress-tracker.md`.

---

# Frontend Development Principles

* React components are responsible only for rendering UI.
* Business workflows belong inside feature modules and custom hooks.
* API communication belongs exclusively inside the `services/` layer.
* Components must remain reusable and presentation-focused.
* Never duplicate backend business logic inside the frontend.
* Never calculate AI recommendations on the client.
* Never perform client-side interpretation of AI-generated data.
* Treat AI responses exactly like any other backend resource.
* Every screen should remain responsive and accessible.
* Every page must gracefully handle loading, success, empty, and error states.

---

# Backend Integration Rules

For every backend API request:

1. Validate user input before sending the request.
2. Invoke the appropriate service method.
3. Display loading indicators while awaiting the response.
4. Handle backend validation errors gracefully.
5. Update UI state using TanStack Query or React state.
6. Display standardized success or error notifications.
7. Never bypass the centralized API service layer.

The frontend must never communicate directly with PostgreSQL or the AI Service.

---

# AI Feature Rules

For every AI-powered feature:

1. Collect user input.
2. Validate the input.
3. Send the request to the backend.
4. Wait for the backend response.
5. Display the AI-generated results exactly as returned.
6. Handle AI-related loading and error states.
7. Never modify, enrich, or regenerate AI content on the client.

The frontend must never:

* Generate recommendations.
* Summarize reviews.
* Analyze sentiment.
* Generate embeddings.
* Perform semantic search.
* Execute prompts.
* Call Groq or Ollama.
* Access vector databases.

Those responsibilities belong exclusively to the DilliBites AI Backend and the DilliBites AI Service.

---

# State Management Rules

## React State

Use React state for:

* Form values.
* Modal visibility.
* Tabs.
* Dropdown selections.
* Temporary UI interactions.

---

## Zustand

Use Zustand only for global UI state:

* Theme.
* Selected filters.
* Global loading indicators.
* User interface preferences.

Do not store server data in Zustand.

---

## TanStack Query

Use TanStack Query for:

* Vendors.
* Reviews.
* Categories.
* Locations.
* Recommendations.
* Similar vendors.
* Trending vendors.
* Trending foods.
* AI-generated summaries.

Never duplicate server state inside React state or Zustand.

---

# Component Rules

* Pages compose feature modules.
* Feature modules compose reusable components.
* Components never call backend APIs directly.
* Components receive data through props or hooks.
* Components remain independent of routing.
* Avoid deeply nested component hierarchies.
* Keep components focused on one visual responsibility.

---

# Error Handling Rules

* Display friendly validation messages.
* Display backend error responses consistently.
* Display AI-related failures gracefully.
* Never expose internal backend or AI Service errors.
* Provide retry options for failed AI requests where appropriate.
* Keep CRUD functionality usable even if AI-powered features are temporarily unavailable.
* Show appropriate empty-state UIs when no data is available.

---

# Before Moving to the Next Unit

1. The current page or feature works end-to-end.
2. Navigation functions correctly.
3. Backend API integration is complete.
4. Loading, success, empty, and error states are implemented.
5. Responsive behavior has been verified.
6. No architecture invariant defined in `architecture.md` has been violated.
7. Components remain reusable and presentation-focused.
8. Server state is managed through TanStack Query.
9. UI state is managed through React state or Zustand as appropriate.
10. `progress-tracker.md` accurately reflects implementation progress.
11. `npm run build` completes successfully.
12. The frontend continues to function correctly even when AI-powered backend endpoints return errors or are temporarily unavailable.

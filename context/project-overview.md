# DilliBites AI Frontend

## Overview

DilliBites AI Frontend is the customer-facing web application for discovering and reviewing street food vendors. Built using React, the application enables users to browse vendors, submit ratings and reviews, search for food based on their preferences, and receive AI-powered recommendations and insights. The frontend communicates exclusively with the DilliBites AI Backend, which manages all business logic and data persistence while acting as a gateway to the DilliBites AI Service for recommendation, review intelligence, semantic search, and conversational food discovery. This architecture allows the frontend to remain lightweight, responsive, and completely independent of AI implementation details.

---

## Goals

1. Build a modern, responsive web application that allows users to discover, review, and explore street food vendors through an intuitive user experience.
2. Consume backend REST APIs to perform all business operations while seamlessly presenting AI-powered recommendations, summaries, and insights to users.
3. Provide a scalable and reusable frontend architecture that separates UI components, business state, routing, and API communication.

---

## Core User Flow

1. The user opens the DilliBites AI web application.
2. The application loads food categories, locations, and featured vendors from the backend.
3. The user browses vendors or searches using filters or natural language.
4. The frontend sends requests to the backend, which retrieves business data and AI-generated recommendations when required.
5. The user views vendor details, ratings, customer reviews, and AI-generated review summaries.
6. The user submits a rating and review for a vendor.
7. The frontend displays updated ratings and AI-generated review analysis after submission.
8. The user explores similar vendors, trending foods, and personalized recommendations powered by the AI Service through the backend.

---

## Features

### Home & Discovery

* Browse featured street food vendors.
* Explore food categories.
* Filter vendors by location, food type, and budget.
* View trending foods and trending vendors.
* Perform natural language food search.
* Display AI-powered recommendations.

### Vendor Management

* View vendor listings.
* View detailed vendor information.
* Display average ratings and review counts.
* Browse customer reviews.
* Display AI-generated review summaries.
* Display similar vendor recommendations.

### Review Experience

* Submit ratings and reviews.
* Edit and delete reviews (if supported by the backend).
* Display AI-generated sentiment analysis.
* Display extracted review keywords and tags.
* Show updated vendor ratings after review submission.

### AI Experience

* Display personalized recommendations.
* Display recommendation explanations.
* Display AI-generated vendor summaries.
* Display trending food insights.
* Display similar vendors.
* Support conversational food search.

### Application Infrastructure

* Client-side routing.
* Responsive layouts.
* Shared UI components.
* API integration layer.
* Global state management.
* Loading states.
* Error handling.
* Notification system.

---

## Scope

### In Scope

* React application.
* Responsive user interface.
* Vendor listing pages.
* Vendor details page.
* Review submission forms.
* Recommendation page.
* Natural language search interface.
* Category and location filters.
* Integration with backend REST APIs.
* Display of AI-generated recommendations and insights.
* Client-side routing.
* Shared component library.
* API service layer.
* Global state management.
* Error handling and loading states.

### Out of Scope

* Business logic implementation.
* Database access.
* SQL queries.
* Authentication and authorization.
* Vendor CRUD implementation.
* Review CRUD implementation.
* Retrieval-Augmented Generation (RAG).
* Prompt engineering.
* Large Language Model (LLM) integration.
* Vector database operations.
* Embedding generation.
* AI Service communication.
* Direct communication with Groq or Ollama.
* Direct communication with the DilliBites AI Service.

---

## Success Criteria

1. Users can browse vendors, categories, locations, and reviews through a responsive web interface powered by backend APIs.
2. Users can successfully submit reviews and ratings, with updated information reflected in the UI.
3. Users can request personalized recommendations, AI-generated summaries, trending insights, and conversational search results without the frontend being aware of AI implementation details.
4. The application consumes only the backend REST APIs and never communicates directly with the DilliBites AI Service.
5. The frontend provides consistent loading states, validation feedback, and error handling across all pages.
6. The application is modular, reusable, and scalable, allowing new business features and AI-powered experiences to be added without major architectural changes.
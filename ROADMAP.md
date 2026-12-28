# Roadmap

This roadmap describes intended work. A milestone should only be marked complete after it has been implemented and tested.

## Phase 1 — Foundation
- [x] Establish a Python project structure.
- [x] Add a command-line chat prototype using the Anthropic API.
- [x] Load credentials from environment variables.
- [x] Keep conversation context during a single run.
- [ ] Add automated tests for API-client behavior.
- [ ] Add structured logging and configurable model parameters.

## Phase 2 — Document workflows
- [ ] Support PDF and text-file ingestion.
- [ ] Extract and normalize document content.
- [ ] Add semantic search over a user's own documents.
- [ ] Provide source-aware answers that identify relevant passages.

## Phase 3 — Persistent assistant
- [ ] Add optional, user-controlled conversation storage.
- [ ] Let users inspect, export, and delete stored data.
- [ ] Add configurable tools with clear permission boundaries.

## Phase 4 — Usability and deployment
- [ ] Build a lightweight web interface.
- [ ] Add a FastAPI service layer.
- [ ] Add documentation, examples, and deployment guidance.
- [ ] Evaluate reliability, latency, and cost.

## Design principles
- Privacy-conscious handling of user data.
- Clear separation between prototype features and planned features.
- Reproducible setup and understandable code.
- Human oversight for consequential actions.

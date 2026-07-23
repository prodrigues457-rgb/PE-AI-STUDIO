# ADR-0014: AI Gateway Isolation from Domain Layer

## Status

Accepted

## Context

PE AI Studio relies on AI/LLM capabilities for document understanding, knowledge extraction, intent decomposition, design language interpretation, and design critique evaluation. OpenAI is the initial provider.

Without isolation, AI SDK calls spread into domain entities and application use cases. This makes the domain untestable (every test requires network calls), creates vendor lock-in (switching from OpenAI requires rewriting business logic), and violates the Constitution (AI assists, never replaces — AI must not be embedded in domain rules).

## Decision

All AI/LLM interactions are isolated in the **AI Gateway** — an infrastructure module that is not a cognitive engine and not a bounded context.

AI Gateway responsibilities:
- LLM Client (text completion, structured output)
- Embedding Client (vector generation)
- Prompt Management (versioned, testable prompt templates as files)
- Rate Limiting, Logging, Cost Tracking
- Model Routing (select appropriate model per task)

Architectural rules:
1. **No AI calls inside the domain layer.** Ever.
2. **No AI calls inside application use cases directly.** Application calls domain ports; infrastructure implements those ports using the AI Gateway.
3. **Prompt templates are infrastructure assets** in `ai_gateway/prompts/` — no business logic.
4. **All AI outputs enter the domain as suggestions** with confidence scores and source references.
5. **The AI Gateway is swappable** — OpenAI is initial; port interface allows future providers.

Domain ports that use AI (KnowledgeExtractor, IntentDecomposer, DesignLanguageInterpreter, CritiqueEvaluator) are defined in the domain. Their implementations live in infrastructure and call the AI Gateway internally.

## Alternatives Considered

**AI calls directly in application use cases.**
Rejected because use cases become untestable and AI-vendor-coupled. Every use case test would require mocking at the application layer instead of the port boundary.

**AI as a domain service with OpenAI SDK.**
Rejected because the domain layer must have zero external dependencies. An "AI Domain Service" with network calls violates Clean Architecture dependency rules.

**Single mega-prompt per operation — no prompt management.**
Rejected because prompts are critical infrastructure assets that must be versioned, tested, and iterated independently from business logic. Hard-coded prompts in code are untestable and unversionable.

**Multiple AI Gateway instances per engine.**
Rejected because centralized AI Gateway enables unified rate limiting, cost tracking, logging, and provider management. Engines share the gateway; they do not each build their own.

## Consequences

**Positive:**
- Domain is fully testable with mock port implementations — no network required.
- AI provider is swappable without domain changes.
- Centralized cost tracking and rate limiting prevent runaway API expenses.
- Prompt iteration happens in infrastructure without touching business rules.

**Negative:**
- Additional indirection: domain port → infrastructure impl → AI Gateway → provider API.
- Prompt engineering becomes a separate discipline from domain modeling.
- AI output quality variability requires confidence scoring and human review gates.

**Alignment:** Software Architecture Bible, Chapter 22 (AI Gateway), Chapter 19 (Clean Architecture).

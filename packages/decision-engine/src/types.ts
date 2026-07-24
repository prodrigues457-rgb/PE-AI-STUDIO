/**
 * Identified intent carried by a {@link DecisionRequest} — IMP05 / DEC08 alignment (foundation).
 */
export interface DecisionIntent {
    readonly intentId: string;
    readonly label: string;
    readonly description?: string;
}

/** Confidence band — DEC01 §10 thresholds (foundation mapping). */
export type DecisionConfidenceLevel = 'low' | 'medium' | 'high';

/**
 * Confidence score — DEC01 §10 (0.0–1.0).
 * Foundation tier derives score deterministically from request completeness only.
 */
export interface DecisionConfidence {
    readonly value: number;
    readonly level: DecisionConfidenceLevel;
}

/** Explainability reason stub — DEC06 foundation (no reasoning engine). */
export interface DecisionReason {
    readonly code: string;
    readonly message: string;
}

/** Future Context Engine binding — contract only (no package import). */
export interface DecisionContextBindingRef {
    readonly contextSessionId?: string;
    readonly projectId?: string;
}

/** Future Memory Engine binding — contract only. */
export interface DecisionMemoryBindingRef {
    readonly memoryScopeRef?: string;
}

/** Future Capability Registry binding — reference only, not resolved. */
export interface DecisionCapabilityRef {
    readonly capabilityId: string;
}

/** Future Event Bus binding — contract only. */
export interface DecisionEventBindingRef {
    readonly channelId?: string;
}

/** Future Agent Orchestrator binding — contract only. */
export interface DecisionAgentBindingRef {
    readonly agentId?: string;
}

/** Future execution pipeline binding — contract only. */
export interface DecisionExecutionPipelineRef {
    readonly pipelineId?: string;
}

/** Optional integration refs for later kernel wiring. */
export interface DecisionIntegrationRefs {
    readonly context?: DecisionContextBindingRef;
    readonly memory?: DecisionMemoryBindingRef;
    readonly capability?: DecisionCapabilityRef;
    readonly events?: DecisionEventBindingRef;
    readonly agent?: DecisionAgentBindingRef;
    readonly execution?: DecisionExecutionPipelineRef;
}

/** Input metadata supplied with a decision request. */
export interface DecisionRequestMetadata {
    readonly source?: string;
    readonly correlationId?: string;
    readonly integration?: DecisionIntegrationRefs;
}

/**
 * Decision request — DEC01 intent envelope (foundation).
 * Does not trigger execution, routing, or retrieval.
 */
export interface DecisionRequest {
    readonly requestId: string;
    readonly intent: DecisionIntent;
    readonly intendedCapabilityRef?: string;
    readonly metadata?: DecisionRequestMetadata;
}

/** Output metadata for an produced decision artefact. */
export interface DecisionMetadata {
    readonly requestId: string;
    readonly decisionId: string;
    readonly decidedAt: string;
    readonly schemaVersion: string;
    readonly integration?: DecisionIntegrationRefs;
}

/**
 * Structured decision output — DEC01 Decision Record foundation slice.
 * Produces commitment metadata only; no execution handoff in SPR02 Task 001.
 */
export interface DecisionResult {
    readonly decisionId: string;
    readonly identifiedIntent: DecisionIntent;
    readonly intendedCapabilityRef: string | null;
    readonly confidence: DecisionConfidence;
    readonly reasons: readonly DecisionReason[];
    readonly metadata: DecisionMetadata;
}

/**
 * Decision Engine — transforms a validated request into a structured decision (DEC01).
 * Does not execute, route, plan, or invoke cognitive engines.
 */
export interface DecisionEngine {
    decide(request: DecisionRequest): DecisionResult;
}

const CAPABILITY_REF_PATTERN = /^CAP-[A-Za-z0-9-]+$/;
const DECISION_ID_PREFIX = 'DEC';

function assertNonEmpty(value: string, field: string): void {
    if (value.trim().length === 0) {
        throw new Error(`${field} is required`);
    }
}

function mapConfidenceLevel(value: number): DecisionConfidenceLevel {
    if (value < 0.45) {
        return 'low';
    }
    if (value < 0.75) {
        return 'medium';
    }
    return 'high';
}

/** Validates a capability reference format without resolving it — DEC07 boundary. */
export function assertCapabilityReference(value: string): void {
    if (!CAPABILITY_REF_PATTERN.test(value)) {
        throw new Error(`Invalid capability reference format: ${value}`);
    }
}

/** Validates {@link DecisionRequest} structural requirements. */
export function validateDecisionRequest(request: DecisionRequest): void {
    assertNonEmpty(request.requestId, 'requestId');
    assertNonEmpty(request.intent.intentId, 'intent.intentId');
    assertNonEmpty(request.intent.label, 'intent.label');

    if (request.intendedCapabilityRef !== undefined) {
        assertCapabilityReference(request.intendedCapabilityRef);
    }
}

/** Creates a deterministic confidence score from request completeness — DEC01 §10 foundation. */
export function deriveStructuralConfidence(request: DecisionRequest): DecisionConfidence {
    let value = 0.45;

    if (request.intendedCapabilityRef !== undefined) {
        value += 0.25;
    }

    if (request.metadata?.integration?.context?.projectId !== undefined) {
        value += 0.1;
    }

    if (request.metadata?.correlationId !== undefined) {
        value += 0.05;
    }

    const normalized = Math.min(1, Number(value.toFixed(2)));
    return Object.freeze({
        value: normalized,
        level: mapConfidenceLevel(normalized),
    });
}

/** Creates a decision identifier — `DEC-{requestId}`. */
export function createDecisionId(requestId: string): string {
    return `${DECISION_ID_PREFIX}-${requestId}`;
}

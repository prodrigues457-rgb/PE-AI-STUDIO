import {
    createDecisionId,
    deriveStructuralConfidence,
    validateDecisionRequest,
    type DecisionEngine,
    type DecisionReason,
    type DecisionRequest,
    type DecisionResult,
} from './types.js';

const SCHEMA_VERSION = '1.0.0';

function freezeIntent(intent: DecisionRequest['intent']): DecisionResult['identifiedIntent'] {
    return Object.freeze({
        intentId: intent.intentId,
        label: intent.label,
        ...(intent.description ? { description: intent.description } : {}),
    });
}

function buildReasons(request: DecisionRequest): readonly DecisionReason[] {
    const reasons: DecisionReason[] = [
        Object.freeze({
            code: 'DEC-STRUCT-VALID',
            message: 'Decision request structure validated',
        }),
        Object.freeze({
            code: 'DEC-INTENT-IDENTIFIED',
            message: `Intent identified: ${request.intent.intentId}`,
        }),
    ];

    if (request.intendedCapabilityRef !== undefined) {
        reasons.push(
            Object.freeze({
                code: 'DEC-CAP-REF-DECLARED',
                message: `Intended capability reference declared: ${request.intendedCapabilityRef}`,
            }),
        );
    } else {
        reasons.push(
            Object.freeze({
                code: 'DEC-CAP-REF-ABSENT',
                message: 'No intended capability reference supplied',
            }),
        );
    }

    return Object.freeze(reasons);
}

function buildResult(request: DecisionRequest): DecisionResult {
    const decisionId = createDecisionId(request.requestId);
    const decidedAt = new Date().toISOString();

    return Object.freeze({
        decisionId,
        identifiedIntent: freezeIntent(request.intent),
        intendedCapabilityRef: request.intendedCapabilityRef ?? null,
        confidence: deriveStructuralConfidence(request),
        reasons: buildReasons(request),
        metadata: Object.freeze({
            requestId: request.requestId,
            decisionId,
            decidedAt,
            schemaVersion: SCHEMA_VERSION,
            ...(request.metadata?.integration ? { integration: request.metadata.integration } : {}),
        }),
    });
}

/** Creates an in-memory {@link DecisionEngine} — DEC01 foundation (SPR02 Task 001). */
export function createDecisionEngine(): DecisionEngine {
    return {
        decide(request: DecisionRequest): DecisionResult {
            validateDecisionRequest(request);
            return buildResult(request);
        },
    };
}

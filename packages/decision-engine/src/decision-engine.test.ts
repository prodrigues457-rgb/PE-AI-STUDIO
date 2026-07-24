import { describe, expect, it } from 'vitest';
import { createDecisionEngine } from './decision-engine.js';
import {
    assertCapabilityReference,
    createDecisionId,
    deriveStructuralConfidence,
    validateDecisionRequest,
    type DecisionRequest,
} from './types.js';

function buildRequest(overrides: Partial<DecisionRequest> = {}): DecisionRequest {
    return {
        requestId: 'req-001',
        intent: {
            intentId: 'intent.model-tower',
            label: 'Model tower massing',
            description: 'Create initial tower massing study',
        },
        intendedCapabilityRef: 'CAP-RH-MODEL-3D',
        metadata: {
            source: 'test-suite',
            correlationId: 'corr-001',
            integration: {
                context: { projectId: 'proj-001', contextSessionId: 'sess-001' },
                capability: { capabilityId: 'CAP-RH-MODEL-3D' },
            },
        },
        ...overrides,
    };
}

describe('DecisionRequest validation', () => {
    it('accepts a valid request', () => {
        expect(() => validateDecisionRequest(buildRequest())).not.toThrow();
    });

    it('rejects empty request identifiers', () => {
        expect(() => validateDecisionRequest(buildRequest({ requestId: '  ' }))).toThrow(
            /requestId is required/,
        );
    });

    it('rejects invalid capability reference formats', () => {
        expect(() => assertCapabilityReference('INVALID')).toThrow(/Invalid capability reference/);
        expect(() =>
            validateDecisionRequest(buildRequest({ intendedCapabilityRef: 'INVALID' })),
        ).toThrow(/Invalid capability reference/);
    });
});

describe('structural confidence', () => {
    it('derives higher confidence when capability and context refs are present', () => {
        const full = deriveStructuralConfidence(buildRequest());
        const minimal = deriveStructuralConfidence({
            requestId: 'req-min',
            intent: buildRequest().intent,
        });

        expect(full.value).toBeGreaterThan(minimal.value);
        expect(full.level).toBe('high');
    });
});

describe('DecisionEngine', () => {
    it('produces a structured decision from a valid request', () => {
        const engine = createDecisionEngine();
        const request = buildRequest();
        const result = engine.decide(request);

        expect(result.decisionId).toBe(createDecisionId('req-001'));
        expect(result.identifiedIntent.intentId).toBe('intent.model-tower');
        expect(result.intendedCapabilityRef).toBe('CAP-RH-MODEL-3D');
        expect(result.confidence.value).toBeGreaterThan(0);
        expect(result.reasons.length).toBeGreaterThan(0);
        expect(result.metadata.requestId).toBe('req-001');
        expect(Object.isFrozen(result)).toBe(true);
    });

    it('is deterministic for identical requests', () => {
        const engine = createDecisionEngine();
        const request = buildRequest({ metadata: { source: 'determinism-test' } });

        const first = engine.decide(request);
        const second = engine.decide(request);

        expect(first.identifiedIntent).toEqual(second.identifiedIntent);
        expect(first.intendedCapabilityRef).toBe(second.intendedCapabilityRef);
        expect(first.confidence).toEqual(second.confidence);
        expect(first.reasons).toEqual(second.reasons);
    });

    it('allows null capability reference in the result', () => {
        const engine = createDecisionEngine();
        const result = engine.decide({
            requestId: 'req-002',
            intent: buildRequest().intent,
            metadata: { source: 'test' },
        });

        expect(result.intendedCapabilityRef).toBeNull();
        expect(result.reasons.some((reason) => reason.code === 'DEC-CAP-REF-ABSENT')).toBe(true);
    });

    it('preserves integration contract refs in metadata without external imports', () => {
        const engine = createDecisionEngine();
        const result = engine.decide(buildRequest());

        expect(result.metadata.integration?.context?.projectId).toBe('proj-001');
        expect(result.metadata.integration?.capability?.capabilityId).toBe('CAP-RH-MODEL-3D');
    });

    it('throws when request validation fails', () => {
        const engine = createDecisionEngine();

        expect(() =>
            engine.decide(buildRequest({ intent: { intentId: '', label: 'invalid' } })),
        ).toThrow(/intent.intentId is required/);
    });
});

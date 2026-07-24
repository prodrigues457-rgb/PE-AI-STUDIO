import { describe, expect, it } from 'vitest';
import { createAgentOrchestrator } from './agent-orchestrator.js';
import {
    assertAgentId,
    createAgentId,
    parseAgentId,
    type AgentRegistrationInput,
} from './types.js';

const TEST_UUID = '550e8400-e29b-41d4-a716-446655440000';

function buildRegistration(
    overrides: Partial<AgentRegistrationInput> & { id: AgentRegistrationInput['id'] },
): AgentRegistrationInput {
    return {
        type: 'AUT-RH',
        capabilities: ['CAP-RH-MODEL-3D'],
        metadata: {
            namespace: 'AUT-RH',
            displayName: 'Rhino Autonomous Agent',
            tags: ['rhino', 'geometry'],
        },
        integration: {
            context: { contextSessionId: 'sess-001', projectId: 'proj-001' },
            memory: { memoryScopeRef: 'MEM-project-scope' },
            capabilities: [{ capabilityId: 'CAP-RH-MODEL-3D' }],
            events: { channelId: 'KRN-EVT-agent-rh' },
        },
        ...overrides,
    };
}

describe('agent identifiers', () => {
    it('creates AGT-{namespace}-{uuid} identifiers', () => {
        const id = createAgentId('AUT-RH', TEST_UUID);
        expect(id.value).toBe(`AGT-AUT-RH-${TEST_UUID}`);
    });

    it('rejects invalid agent id formats', () => {
        expect(() => createAgentId('AUT-RH', 'not-a-uuid')).toThrow(/Invalid agent id format/);
        expect(() => assertAgentId('INVALID')).toThrow(/Invalid agent id format/);
    });

    it('parses valid agent ids', () => {
        const id = parseAgentId(`AGT-AUT-RH-${TEST_UUID}`);
        expect(id.value).toBe(`AGT-AUT-RH-${TEST_UUID}`);
    });
});

describe('AgentOrchestrator', () => {
    it('registers and retrieves an agent by id', () => {
        const orchestrator = createAgentOrchestrator();
        const input = buildRegistration({ id: createAgentId('AUT-RH', TEST_UUID) });
        const registered = orchestrator.register(input);

        expect(registered.status).toBe('registered');
        expect(orchestrator.getById(input.id)).toEqual(registered);
        expect(orchestrator.count()).toBe(1);
    });

    it('rejects duplicate registration', () => {
        const orchestrator = createAgentOrchestrator();
        const input = buildRegistration({ id: createAgentId('AUT-RH', TEST_UUID) });
        orchestrator.register(input);

        expect(() => orchestrator.register(input)).toThrow(/Agent already registered/);
    });

    it('unregisters an agent', () => {
        const orchestrator = createAgentOrchestrator();
        const id = createAgentId('AUT-RH', TEST_UUID);
        orchestrator.register(buildRegistration({ id }));

        expect(orchestrator.unregister(id)).toBe(true);
        expect(orchestrator.getById(id)).toBeNull();
        expect(orchestrator.unregister(id)).toBe(false);
    });

    it('finds agents by capability reference', () => {
        const orchestrator = createAgentOrchestrator();
        orchestrator.register(buildRegistration({ id: createAgentId('AUT-RH', TEST_UUID) }));
        orchestrator.register(
            buildRegistration({
                id: createAgentId('AUT-GH', '660e8400-e29b-41d4-a716-446655440001'),
                type: 'AUT-GH',
                capabilities: ['CAP-GH-BAKE-GEOM'],
                metadata: {
                    namespace: 'AUT-GH',
                    displayName: 'Grasshopper Agent',
                    tags: ['grasshopper'],
                },
            }),
        );

        expect(orchestrator.findByCapability('CAP-RH-MODEL-3D')).toHaveLength(1);
        expect(orchestrator.findByCapability('CAP-GH-BAKE-GEOM')).toHaveLength(1);
    });

    it('finds agents by status', () => {
        const orchestrator = createAgentOrchestrator();
        const id = createAgentId('AUT-RH', TEST_UUID);
        orchestrator.register(buildRegistration({ id, status: 'idle' }));
        orchestrator.register(
            buildRegistration({
                id: createAgentId('AUT-GH', '660e8400-e29b-41d4-a716-446655440001'),
                status: 'busy',
                type: 'AUT-GH',
                capabilities: ['CAP-GH-BAKE-GEOM'],
                metadata: {
                    namespace: 'AUT-GH',
                    displayName: 'Grasshopper Agent',
                    tags: ['grasshopper'],
                },
            }),
        );

        expect(orchestrator.findByStatus('idle')).toHaveLength(1);
        expect(orchestrator.findByStatus('busy')).toHaveLength(1);
    });

    it('finds agents by tag', () => {
        const orchestrator = createAgentOrchestrator();
        orchestrator.register(buildRegistration({ id: createAgentId('AUT-RH', TEST_UUID) }));

        expect(orchestrator.findByTag('geometry')).toHaveLength(1);
        expect(orchestrator.findByTag('missing')).toHaveLength(0);
    });

    it('updates lifecycle status without executing agents', () => {
        const orchestrator = createAgentOrchestrator();
        const id = createAgentId('AUT-RH', TEST_UUID);
        orchestrator.register(buildRegistration({ id }));

        const active = orchestrator.updateStatus(id, 'active');
        const retired = orchestrator.updateStatus(id, 'retired');

        expect(active.status).toBe('active');
        expect(retired.status).toBe('retired');
        expect(retired.updatedAt >= active.updatedAt).toBe(true);
    });

    it('stores integration contract refs without external package imports', () => {
        const orchestrator = createAgentOrchestrator();
        const registered = orchestrator.register(
            buildRegistration({ id: createAgentId('AUT-RH', TEST_UUID) }),
        );

        expect(registered.integration?.context?.projectId).toBe('proj-001');
        expect(registered.integration?.events?.channelId).toBe('KRN-EVT-agent-rh');
        expect(Object.isFrozen(registered)).toBe(true);
    });

    it('throws when updating status of a missing agent', () => {
        const orchestrator = createAgentOrchestrator();
        const id = createAgentId('AUT-RH', TEST_UUID);

        expect(() => orchestrator.updateStatus(id, 'active')).toThrow(/Agent not found/);
    });
});

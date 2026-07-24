import { describe, expect, it } from 'vitest';
import { createMemoryEngine } from './memory-engine.js';
import { createMemoryStore } from './memory-store.js';
import {
    createMemoryId,
    parseMemoryId,
    type MemoryMetadata,
    type MemoryRegistrationInput,
} from './types.js';

const TEST_UUID = '550e8400-e29b-41d4-a716-446655440000';

function buildMetadata(scope: MemoryRegistrationInput['scope']): MemoryMetadata {
    return {
        provenance: {
            sourceEngine: 'test-engine',
            recordedAt: '2026-07-23T00:00:00.000Z',
        },
        context: {
            projectId: 'proj-001',
            sessionId: 'sess-001',
        },
        createdAt: '2026-07-23T00:00:00.000Z',
        updatedAt: '2026-07-23T00:00:00.000Z',
        retentionPolicy: 'project-default',
        ownerScope: scope,
        schemaVersion: '1.0.0',
    };
}

function buildRegistration(
    scope: MemoryRegistrationInput['scope'] = 'project',
): MemoryRegistrationInput {
    return {
        id: createMemoryId(scope, TEST_UUID),
        type: 'semantic',
        scope,
        lifecycle: 'created',
        payload: { fact: 'initial' },
        metadata: buildMetadata(scope),
    };
}

describe('memory identifiers', () => {
    it('creates MEM-{scope}-{uuid} identifiers', () => {
        const id = createMemoryId('project', TEST_UUID);
        expect(id.value).toBe(`MEM-project-${TEST_UUID}`);
    });

    it('rejects invalid identifier formats', () => {
        expect(() => createMemoryId('project', 'not-a-uuid')).toThrow(/Invalid memory id format/);
        expect(() => parseMemoryId('MEM-invalid')).toThrow(/Invalid memory id format/);
    });
});

describe('MemoryStore', () => {
    it('enforces append-only version chains', () => {
        const store = createMemoryStore();
        const registration = buildRegistration();
        const base = {
            ...registration,
            version: 1,
        };

        store.append(base);
        expect(() =>
            store.append({
                ...base,
                version: 3,
                payload: { fact: 'skip' },
            }),
        ).toThrow(/Append-only violation/);
    });
});

describe('MemoryEngine', () => {
    it('registers and retrieves a memory entry', () => {
        const engine = createMemoryEngine();
        const input = buildRegistration();
        const registered = engine.register(input);

        expect(registered.version).toBe(1);
        expect(engine.retrieve(input.id)).toEqual(registered);
    });

    it('rejects duplicate registration for the same id', () => {
        const engine = createMemoryEngine();
        const input = buildRegistration();
        engine.register(input);

        expect(() => engine.register(input)).toThrow(/Memory already registered/);
    });

    it('updates append-only preserving prior versions', () => {
        const engine = createMemoryEngine();
        const input = buildRegistration();
        engine.register(input);

        const updated = engine.update(input.id, {
            lifecycle: 'active',
            payload: { fact: 'updated' },
        });

        expect(updated.version).toBe(2);
        expect(updated.lifecycle).toBe('active');
        expect(updated.payload).toEqual({ fact: 'updated' });
        expect(engine.retrieveVersion(input.id, 1)?.payload).toEqual({ fact: 'initial' });
        expect(engine.listVersions(input.id)).toHaveLength(2);
    });

    it('lists latest entries by scope', () => {
        const engine = createMemoryEngine();
        const projectMemory = buildRegistration('project');
        const sessionMemory = {
            ...buildRegistration('session'),
            id: createMemoryId('session', '660e8400-e29b-41d4-a716-446655440001'),
        };

        engine.register(projectMemory);
        engine.register(sessionMemory);

        expect(engine.list('project')).toHaveLength(1);
        expect(engine.list('session')).toHaveLength(1);
        expect(engine.list('organization')).toHaveLength(0);
    });

    it('throws when updating a missing memory id', () => {
        const engine = createMemoryEngine();
        const id = createMemoryId('project', TEST_UUID);

        expect(() => engine.update(id, { lifecycle: 'active' })).toThrow(/Memory not found/);
    });

    it('composes with an injected memory store', () => {
        const store = createMemoryStore();
        const engine = createMemoryEngine(store);
        const input = buildRegistration();

        engine.register(input);
        expect(store.has(input.id)).toBe(true);
    });
});

import { describe, expect, it } from 'vitest';
import { createCapabilityRegistry } from './capability-registry.js';
import { createCapabilityId, type CapabilityDefinition } from './types.js';

function buildCapability(
    overrides: Partial<CapabilityDefinition> & { id: CapabilityDefinition['id'] },
): CapabilityDefinition {
    return {
        type: 'tool',
        name: 'Rhino 3D Modeling',
        version: '1.0.0',
        metadata: {
            skills: ['geometry.modeling'],
            tags: ['rhino', 'modeling'],
            description: 'Creates and edits 3D geometry in Rhino',
        },
        compatibility: {
            supportedSoftware: ['rhino'],
            platforms: ['win', 'mac'],
            dependencies: ['CAP-RH-SESSION'],
        },
        routingHints: {
            agents: ['AUT-RH'],
            tools: ['rhino.model.create'],
            software: ['SW-RH'],
        },
        registeredAt: '2026-07-23T00:00:00.000Z',
        ...overrides,
    };
}

describe('capability identifiers', () => {
    it('accepts CAP-* identifiers per DEC07 examples', () => {
        const id = createCapabilityId('CAP-RH-MODEL-3D');
        expect(id.value).toBe('CAP-RH-MODEL-3D');
    });

    it('rejects invalid capability id formats', () => {
        expect(() => createCapabilityId('INVALID-ID')).toThrow(/Invalid capability id format/);
    });
});

describe('CapabilityRegistry', () => {
    it('registers and retrieves a capability by id', () => {
        const registry = createCapabilityRegistry();
        const definition = buildCapability({ id: createCapabilityId('CAP-RH-MODEL-3D') });

        registry.register(definition);

        expect(registry.getById(definition.id)).toEqual(definition);
        expect(registry.has(definition.id)).toBe(true);
        expect(registry.count()).toBe(1);
    });

    it('rejects duplicate registration', () => {
        const registry = createCapabilityRegistry();
        const definition = buildCapability({ id: createCapabilityId('CAP-RH-MODEL-3D') });
        registry.register(definition);

        expect(() => registry.register(definition)).toThrow(/Capability already registered/);
    });

    it('unregisters a capability', () => {
        const registry = createCapabilityRegistry();
        const definition = buildCapability({ id: createCapabilityId('CAP-RH-MODEL-3D') });
        registry.register(definition);

        expect(registry.unregister(definition.id)).toBe(true);
        expect(registry.getById(definition.id)).toBeNull();
        expect(registry.unregister(definition.id)).toBe(false);
    });

    it('finds capabilities by category (type)', () => {
        const registry = createCapabilityRegistry();
        registry.register(
            buildCapability({ id: createCapabilityId('CAP-RH-MODEL-3D'), type: 'tool' }),
        );
        registry.register(
            buildCapability({
                id: createCapabilityId('CAP-GH-BAKE-GEOM'),
                type: 'software',
                name: 'Grasshopper Bake',
                compatibility: { supportedSoftware: ['grasshopper'] },
                metadata: { skills: ['parametric.bake'], tags: ['grasshopper'] },
            }),
        );

        expect(registry.findByCategory('tool')).toHaveLength(1);
        expect(registry.findByCategory('software')).toHaveLength(1);
    });

    it('finds capabilities by tag', () => {
        const registry = createCapabilityRegistry();
        registry.register(buildCapability({ id: createCapabilityId('CAP-RH-MODEL-3D') }));
        registry.register(
            buildCapability({
                id: createCapabilityId('CAP-GH-BAKE-GEOM'),
                metadata: { skills: ['parametric.bake'], tags: ['grasshopper', 'bake'] },
                compatibility: { supportedSoftware: ['grasshopper'] },
            }),
        );

        expect(registry.findByTag('modeling')).toHaveLength(1);
        expect(registry.findByTag('bake')).toHaveLength(1);
        expect(registry.findByTag('missing')).toHaveLength(0);
    });

    it('finds capabilities by supported software', () => {
        const registry = createCapabilityRegistry();
        registry.register(buildCapability({ id: createCapabilityId('CAP-RH-MODEL-3D') }));
        registry.register(
            buildCapability({
                id: createCapabilityId('CAP-REVIT-SHEET'),
                compatibility: { supportedSoftware: ['revit'] },
                metadata: { skills: ['bim.sheets'], tags: ['revit'] },
            }),
        );

        expect(registry.findBySupportedSoftware('rhino')).toHaveLength(1);
        expect(registry.findBySupportedSoftware('revit')).toHaveLength(1);
        expect(registry.findBySupportedSoftware('autocad')).toHaveLength(0);
    });

    it('lists multiple registered capabilities', () => {
        const registry = createCapabilityRegistry();
        registry.register(buildCapability({ id: createCapabilityId('CAP-RH-MODEL-3D') }));
        registry.register(
            buildCapability({
                id: createCapabilityId('CAP-GH-BAKE-GEOM'),
                compatibility: { supportedSoftware: ['grasshopper'] },
                metadata: { skills: ['parametric.bake'], tags: ['grasshopper'] },
            }),
        );

        expect(registry.list()).toHaveLength(2);
    });

    it('validates semver version on registration', () => {
        const registry = createCapabilityRegistry();
        const definition = buildCapability({
            id: createCapabilityId('CAP-RH-MODEL-3D'),
            version: 'not-semver',
        });

        expect(() => registry.register(definition)).toThrow(/semver required/);
    });

    it('returns immutable registered definitions', () => {
        const registry = createCapabilityRegistry();
        const definition = buildCapability({ id: createCapabilityId('CAP-RH-MODEL-3D') });
        registry.register(definition);

        const stored = registry.getById(definition.id);
        expect(Object.isFrozen(stored)).toBe(true);
        expect(Object.isFrozen(stored?.metadata.tags)).toBe(true);
        expect(() => {
            (stored?.metadata.tags as string[]).push('mutated');
        }).toThrow();
    });
});

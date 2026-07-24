import {
    assertSemverVersion,
    type CapabilityDefinition,
    type CapabilityRegistry,
    type CapabilityType,
    type SupportedSoftware,
} from './types.js';

function freezeDefinition(definition: CapabilityDefinition): CapabilityDefinition {
    return Object.freeze({
        ...definition,
        id: Object.freeze({ ...definition.id }),
        metadata: Object.freeze({
            ...definition.metadata,
            skills: Object.freeze([...definition.metadata.skills]),
            tags: Object.freeze([...definition.metadata.tags]),
            ...(definition.metadata.costProfile
                ? { costProfile: Object.freeze({ ...definition.metadata.costProfile }) }
                : {}),
        }),
        compatibility: Object.freeze({
            ...definition.compatibility,
            supportedSoftware: Object.freeze([...definition.compatibility.supportedSoftware]),
            ...(definition.compatibility.platforms
                ? { platforms: Object.freeze([...definition.compatibility.platforms]) }
                : {}),
            ...(definition.compatibility.dependencies
                ? { dependencies: Object.freeze([...definition.compatibility.dependencies]) }
                : {}),
        }),
        ...(definition.routingHints
            ? {
                  routingHints: Object.freeze({
                      ...definition.routingHints,
                      ...(definition.routingHints.agents
                          ? { agents: Object.freeze([...definition.routingHints.agents]) }
                          : {}),
                      ...(definition.routingHints.tools
                          ? { tools: Object.freeze([...definition.routingHints.tools]) }
                          : {}),
                      ...(definition.routingHints.software
                          ? { software: Object.freeze([...definition.routingHints.software]) }
                          : {}),
                  }),
              }
            : {}),
    });
}

function validateDefinition(definition: CapabilityDefinition): void {
    assertSemverVersion(definition.version);

    if (definition.name.trim().length === 0) {
        throw new Error('Capability name is required');
    }

    if (definition.metadata.skills.length === 0 && definition.metadata.tags.length === 0) {
        throw new Error('Capability must declare at least one skill or tag');
    }

    if (definition.compatibility.supportedSoftware.length === 0) {
        throw new Error('Capability must declare at least one supported software target');
    }
}

/**
 * Creates an in-memory {@link CapabilityRegistry} — KRN09 foundation (SPR01).
 */
export function createCapabilityRegistry(): CapabilityRegistry {
    const records = new Map<string, CapabilityDefinition>();

    const listValues = (): CapabilityDefinition[] => [...records.values()];

    return {
        register(definition: CapabilityDefinition): void {
            validateDefinition(definition);

            if (records.has(definition.id.value)) {
                throw new Error(`Capability already registered: ${definition.id.value}`);
            }

            records.set(definition.id.value, freezeDefinition(definition));
        },

        unregister(id: CapabilityDefinition['id']): boolean {
            return records.delete(id.value);
        },

        getById(id: CapabilityDefinition['id']): CapabilityDefinition | null {
            return records.get(id.value) ?? null;
        },

        has(id: CapabilityDefinition['id']): boolean {
            return records.has(id.value);
        },

        list(): readonly CapabilityDefinition[] {
            return Object.freeze(listValues());
        },

        findByCategory(type: CapabilityType): readonly CapabilityDefinition[] {
            return Object.freeze(listValues().filter((entry) => entry.type === type));
        },

        findByTag(tag: string): readonly CapabilityDefinition[] {
            return Object.freeze(listValues().filter((entry) => entry.metadata.tags.includes(tag)));
        },

        findBySupportedSoftware(software: SupportedSoftware): readonly CapabilityDefinition[] {
            return Object.freeze(
                listValues().filter((entry) =>
                    entry.compatibility.supportedSoftware.includes(software),
                ),
            );
        },

        count(): number {
            return records.size;
        },
    };
}

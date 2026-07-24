import type {
    AgentDefinition,
    AgentId,
    AgentOrchestrator,
    AgentRegistrationInput,
    AgentStatus,
} from './types.js';

function freezeDefinition(definition: AgentDefinition): AgentDefinition {
    return Object.freeze({
        ...definition,
        id: Object.freeze({ ...definition.id }),
        capabilities: Object.freeze([...definition.capabilities]),
        metadata: Object.freeze({
            ...definition.metadata,
            tags: Object.freeze([...definition.metadata.tags]),
        }),
        ...(definition.integration
            ? {
                  integration: Object.freeze({
                      ...definition.integration,
                      ...(definition.integration.context
                          ? { context: Object.freeze({ ...definition.integration.context }) }
                          : {}),
                      ...(definition.integration.memory
                          ? { memory: Object.freeze({ ...definition.integration.memory }) }
                          : {}),
                      ...(definition.integration.capabilities
                          ? {
                                capabilities: Object.freeze(
                                    definition.integration.capabilities.map((entry) =>
                                        Object.freeze({ ...entry }),
                                    ),
                                ),
                            }
                          : {}),
                      ...(definition.integration.events
                          ? { events: Object.freeze({ ...definition.integration.events }) }
                          : {}),
                  }),
              }
            : {}),
    });
}

function validateRegistration(input: AgentRegistrationInput): void {
    if (input.type.trim().length === 0) {
        throw new Error('Agent type is required');
    }

    if (input.metadata.displayName.trim().length === 0) {
        throw new Error('Agent display name is required');
    }

    if (input.capabilities.length === 0) {
        throw new Error('Agent must declare at least one capability reference');
    }
}

/**
 * Creates an in-memory {@link AgentOrchestrator} — KRN02 foundation (SPR01).
 */
export function createAgentOrchestrator(): AgentOrchestrator {
    const agents = new Map<string, AgentDefinition>();

    const listValues = (): AgentDefinition[] => [...agents.values()];

    return {
        register(input: AgentRegistrationInput): AgentDefinition {
            validateRegistration(input);

            if (agents.has(input.id.value)) {
                throw new Error(`Agent already registered: ${input.id.value}`);
            }

            const timestamp = new Date().toISOString();
            const definition = freezeDefinition({
                id: input.id,
                type: input.type,
                capabilities: [...input.capabilities],
                metadata: {
                    namespace: input.metadata.namespace,
                    displayName: input.metadata.displayName,
                    tags: [...input.metadata.tags],
                    ...(input.metadata.description
                        ? { description: input.metadata.description }
                        : {}),
                },
                status: input.status ?? 'registered',
                ...(input.integration ? { integration: input.integration } : {}),
                registeredAt: timestamp,
                updatedAt: timestamp,
            });

            agents.set(definition.id.value, definition);
            return definition;
        },

        unregister(id: AgentId): boolean {
            return agents.delete(id.value);
        },

        getById(id: AgentId): AgentDefinition | null {
            return agents.get(id.value) ?? null;
        },

        has(id: AgentId): boolean {
            return agents.has(id.value);
        },

        list(): readonly AgentDefinition[] {
            return Object.freeze(listValues());
        },

        findByCapability(capabilityId: string): readonly AgentDefinition[] {
            return Object.freeze(
                listValues().filter((agent) => agent.capabilities.includes(capabilityId)),
            );
        },

        findByStatus(status: AgentStatus): readonly AgentDefinition[] {
            return Object.freeze(listValues().filter((agent) => agent.status === status));
        },

        findByTag(tag: string): readonly AgentDefinition[] {
            return Object.freeze(listValues().filter((agent) => agent.metadata.tags.includes(tag)));
        },

        updateStatus(id: AgentId, status: AgentStatus): AgentDefinition {
            const current = agents.get(id.value);
            if (current === undefined) {
                throw new Error(`Agent not found: ${id.value}`);
            }

            const updated = freezeDefinition({
                ...current,
                status,
                updatedAt: new Date().toISOString(),
            });

            agents.set(id.value, updated);
            return updated;
        },

        count(): number {
            return agents.size;
        },
    };
}

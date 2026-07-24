import { createMemoryStore } from './memory-store.js';
import type {
    MemoryEngine,
    MemoryEntry,
    MemoryId,
    MemoryRegistrationInput,
    MemoryScope,
    MemoryStore,
    MemoryUpdateInput,
} from './types.js';

function cloneMetadataForUpdate(
    metadata: MemoryEntry['metadata'],
    updatedAt: string,
): MemoryEntry['metadata'] {
    return {
        provenance: { ...metadata.provenance },
        context: { ...metadata.context },
        createdAt: metadata.createdAt,
        updatedAt,
        retentionPolicy: metadata.retentionPolicy,
        ownerScope: metadata.ownerScope,
        schemaVersion: metadata.schemaVersion,
    };
}

/**
 * Creates the in-memory {@link MemoryEngine} — IMP03 foundation orchestrator.
 */
export function createMemoryEngine(store: MemoryStore = createMemoryStore()): MemoryEngine {
    return {
        register(input: MemoryRegistrationInput): MemoryEntry {
            if (store.has(input.id)) {
                throw new Error(`Memory already registered: ${input.id.value}`);
            }

            const entry: MemoryEntry = {
                id: input.id,
                type: input.type,
                scope: input.scope,
                lifecycle: input.lifecycle,
                version: 1,
                payload: input.payload,
                metadata: input.metadata,
            };

            store.append(entry);
            const latest = store.getLatest(input.id);
            if (latest === null) {
                throw new Error(`Failed to register memory: ${input.id.value}`);
            }
            return latest;
        },

        retrieve(id: MemoryId): MemoryEntry | null {
            return store.getLatest(id);
        },

        retrieveVersion(id: MemoryId, version: number): MemoryEntry | null {
            return store.getVersion(id, version);
        },

        update(id: MemoryId, patch: MemoryUpdateInput): MemoryEntry {
            const current = store.getLatest(id);
            if (current === null) {
                throw new Error(`Memory not found: ${id.value}`);
            }

            const updatedAt = new Date().toISOString();
            const next: MemoryEntry = {
                id: current.id,
                type: current.type,
                scope: current.scope,
                lifecycle: patch.lifecycle ?? current.lifecycle,
                version: current.version + 1,
                payload: patch.payload ?? current.payload,
                metadata: cloneMetadataForUpdate(current.metadata, updatedAt),
            };

            store.append(next);
            const latest = store.getLatest(id);
            if (latest === null) {
                throw new Error(`Failed to update memory: ${id.value}`);
            }
            return latest;
        },

        list(scope: MemoryScope): readonly MemoryEntry[] {
            return store.listLatestByScope(scope);
        },

        listVersions(id: MemoryId): readonly MemoryEntry[] {
            return store.listVersions(id);
        },
    };
}

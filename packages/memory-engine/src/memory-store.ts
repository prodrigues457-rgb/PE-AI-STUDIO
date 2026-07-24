import type { MemoryEntry, MemoryId, MemoryScope, MemoryStore } from './types.js';

function freezeEntry(entry: MemoryEntry): MemoryEntry {
    return Object.freeze({
        ...entry,
        id: Object.freeze({ ...entry.id }),
        payload: Object.freeze({ ...entry.payload }),
        metadata: Object.freeze({
            ...entry.metadata,
            provenance: Object.freeze({ ...entry.metadata.provenance }),
            context: Object.freeze({ ...entry.metadata.context }),
        }),
    });
}

/**
 * In-memory append-only {@link MemoryStore} — IMP03 provider stub for SPR01.
 */
export function createMemoryStore(): MemoryStore {
    const chains = new Map<string, MemoryEntry[]>();

    const getChain = (id: MemoryId): MemoryEntry[] => chains.get(id.value) ?? [];

    return {
        append(entry: MemoryEntry): void {
            const chain = getChain(entry.id);
            const latest = chain.at(-1);

            if (latest === undefined) {
                if (entry.version !== 1) {
                    throw new Error(`First version for ${entry.id.value} must be 1`);
                }
            } else if (entry.version !== latest.version + 1) {
                throw new Error(
                    `Append-only violation for ${entry.id.value}: expected version ${latest.version + 1}, got ${entry.version}`,
                );
            }

            chains.set(entry.id.value, [...chain, freezeEntry(entry)]);
        },

        getLatest(id: MemoryId): MemoryEntry | null {
            return getChain(id).at(-1) ?? null;
        },

        getVersion(id: MemoryId, version: number): MemoryEntry | null {
            return getChain(id).find((entry) => entry.version === version) ?? null;
        },

        listVersions(id: MemoryId): readonly MemoryEntry[] {
            return Object.freeze([...getChain(id)]);
        },

        listLatestByScope(scope: MemoryScope): readonly MemoryEntry[] {
            const latestEntries: MemoryEntry[] = [];
            for (const chain of chains.values()) {
                const latest = chain.at(-1);
                if (latest !== undefined && latest.scope === scope) {
                    latestEntries.push(latest);
                }
            }
            return Object.freeze(latestEntries);
        },

        has(id: MemoryId): boolean {
            return chains.has(id.value);
        },
    };
}

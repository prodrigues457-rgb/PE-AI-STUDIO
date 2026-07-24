/**
 * Memory scopes per IMP03 §4.1 (`MeP10` owner scope).
 * Maps to session · project · organization · global boundaries.
 */
export type MemoryScope = 'session' | 'project' | 'organization' | 'global';

/**
 * Canonical memory types per IMP03 §4.1 / MA §5 (CA-03 classification).
 * Infrastructure tier — no cognitive classification logic in this sprint.
 */
export type MemoryType = 'operational' | 'episodic' | 'semantic' | 'procedural';

/**
 * Lifecycle states per IMP03 §4.1.
 * Transitions are not enforced cognitively in this foundation sprint.
 */
export type MemoryLifecycle = 'created' | 'active' | 'consolidated' | 'archived' | 'forgotten';

/** Branded memory identifier — format `MEM-{scope}-{uuid}` (IMP03 §4.1). */
export interface MemoryId {
    readonly value: string;
}

/** Provenance anchor — IMP03 §4.7 / MeR1. */
export interface MemoryProvenance {
    readonly sourceEngine: string;
    readonly recordedAt: string;
}

/** Context binding — IMP03 §4.2 / MeR2. */
export interface MemoryContextRef {
    readonly sessionId?: string;
    readonly projectId?: string;
    readonly userId?: string;
}

/** Required metadata envelope — IMP03 §4.7. */
export interface MemoryMetadata {
    readonly provenance: MemoryProvenance;
    readonly context: MemoryContextRef;
    readonly createdAt: string;
    readonly updatedAt: string;
    readonly retentionPolicy: string;
    readonly ownerScope: MemoryScope;
    readonly schemaVersion: string;
}

/** Schema-validated payload container — IMP03 §4.2. */
export interface MemoryPayload {
    readonly [key: string]: unknown;
}

/**
 * Versioned memory entry — IMP03 §4.2.
 * Updates produce a new version row (append-only — MeR4 / IMP03R8).
 */
export interface MemoryEntry {
    readonly id: MemoryId;
    readonly type: MemoryType;
    readonly scope: MemoryScope;
    readonly lifecycle: MemoryLifecycle;
    readonly version: number;
    readonly payload: MemoryPayload;
    readonly metadata: MemoryMetadata;
}

/** Input for first registration — version assigned by the engine. */
export interface MemoryRegistrationInput {
    readonly id: MemoryId;
    readonly type: MemoryType;
    readonly scope: MemoryScope;
    readonly lifecycle: MemoryLifecycle;
    readonly payload: MemoryPayload;
    readonly metadata: MemoryMetadata;
}

/** Partial mutation for append-only updates — no in-place overwrite. */
export interface MemoryUpdateInput {
    readonly payload?: MemoryPayload;
    readonly lifecycle?: MemoryLifecycle;
}

/**
 * Append-only storage port — IMP03 Memory Store / Memory Repository foundation.
 * Persistence providers (PostgreSQL, vector, etc.) plug in behind this interface later.
 */
export interface MemoryStore {
    append(entry: MemoryEntry): void;
    getLatest(id: MemoryId): MemoryEntry | null;
    getVersion(id: MemoryId, version: number): MemoryEntry | null;
    listVersions(id: MemoryId): readonly MemoryEntry[];
    listLatestByScope(scope: MemoryScope): readonly MemoryEntry[];
    has(id: MemoryId): boolean;
}

/**
 * Memory Engine public port — IMP03 subsystem orchestration (foundation).
 * All writes flow through the engine — IMP03R2.
 */
export interface MemoryEngine {
    register(input: MemoryRegistrationInput): MemoryEntry;
    retrieve(id: MemoryId): MemoryEntry | null;
    retrieveVersion(id: MemoryId, version: number): MemoryEntry | null;
    update(id: MemoryId, patch: MemoryUpdateInput): MemoryEntry;
    list(scope: MemoryScope): readonly MemoryEntry[];
    listVersions(id: MemoryId): readonly MemoryEntry[];
}

/** Reserved snapshot id — `MS-{project}-{n}` per MA official artefacts. */
export type MemorySnapshotId = `MS-${string}-${number}`;

/** Reserved history id prefix — `MEM_HIST_*` per MEM01 §3. */
export type MemoryHistoryId = `MEM_HIST_${string}`;

const MEMORY_ID_PATTERN =
    /^MEM-(session|project|organization|global)-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/**
 * Creates a validated {@link MemoryId} — IMP03 `MEM-{scope}-{uuid}`.
 */
export function createMemoryId(scope: MemoryScope, uuid: string): MemoryId {
    const value = `MEM-${scope}-${uuid}`;
    if (!MEMORY_ID_PATTERN.test(value)) {
        throw new Error(`Invalid memory id format: ${value}`);
    }
    return Object.freeze({ value });
}

/** Validates an existing memory id string. */
export function parseMemoryId(value: string): MemoryId {
    if (!MEMORY_ID_PATTERN.test(value)) {
        throw new Error(`Invalid memory id format: ${value}`);
    }
    return Object.freeze({ value });
}

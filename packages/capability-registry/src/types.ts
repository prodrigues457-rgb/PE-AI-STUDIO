/**
 * Capability kinds per DEC07 §4.2 (`CRT_CAP_*` type field).
 * Used as registry category for discovery queries.
 */
export type CapabilityType = 'agent' | 'tool' | 'software' | 'pipeline' | 'skill';

/**
 * Host software identifiers routable by DEC07 / AUT15 catalog.
 * Distinct from {@link CapabilityType} `software` records.
 */
export type SupportedSoftware =
    'rhino' | 'grasshopper' | 'revit' | 'autocad' | 'qgis' | '3ds-max' | 'unknown';

/** Stable capability identifier — DEC07 `capability_id` / KRN09 `KRN_CAP_*` id. */
export interface CapabilityId {
    readonly value: string;
}

/** Metadata envelope — KRN09 metadata (skills · tags · cost). */
export interface CapabilityMetadata {
    readonly skills: readonly string[];
    readonly tags: readonly string[];
    readonly description?: string;
    readonly costProfile?: {
        readonly compute: 'low' | 'medium' | 'high';
        readonly license: 'low' | 'medium' | 'high';
        readonly time: 'fixed' | 'variable';
    };
}

/** Compatibility slice — KRN09 compatibility (platform · deps · software). */
export interface CapabilityCompatibility {
    readonly supportedSoftware: readonly SupportedSoftware[];
    readonly platforms?: readonly string[];
    readonly dependencies?: readonly string[];
}

/** Routing hints — KRN09 routing hints (agent · tool · software refs). Discovery only in SPR01. */
export interface CapabilityRoutingHints {
    readonly agents?: readonly string[];
    readonly tools?: readonly string[];
    readonly software?: readonly string[];
}

/**
 * Capability record — KRN09 `KRN_CAP_*` / DEC07 `CRT_CAP_*` foundation shape.
 * Permissions · health probes · routing policy deferred to later sprints.
 */
export interface CapabilityDefinition {
    readonly id: CapabilityId;
    readonly type: CapabilityType;
    readonly name: string;
    readonly version: string;
    readonly metadata: CapabilityMetadata;
    readonly compatibility: CapabilityCompatibility;
    readonly routingHints?: CapabilityRoutingHints;
    readonly registeredAt: string;
}

/**
 * Capability Registry — KRN09 discovery infrastructure consumed by DEC07 / KRN02.
 */
export interface CapabilityRegistry {
    register(definition: CapabilityDefinition): void;
    unregister(id: CapabilityId): boolean;
    getById(id: CapabilityId): CapabilityDefinition | null;
    has(id: CapabilityId): boolean;
    list(): readonly CapabilityDefinition[];
    findByCategory(type: CapabilityType): readonly CapabilityDefinition[];
    findByTag(tag: string): readonly CapabilityDefinition[];
    findBySupportedSoftware(software: SupportedSoftware): readonly CapabilityDefinition[];
    count(): number;
}

const CAPABILITY_ID_PATTERN = /^CAP-[A-Za-z0-9-]+$/;
const SEMVER_PATTERN = /^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$/;

/** Creates a validated {@link CapabilityId}. */
export function createCapabilityId(value: string): CapabilityId {
    if (!CAPABILITY_ID_PATTERN.test(value)) {
        throw new Error(`Invalid capability id format: ${value}`);
    }
    return Object.freeze({ value });
}

/** Parses and validates an existing capability id string. */
export function parseCapabilityId(value: string): CapabilityId {
    return createCapabilityId(value);
}

/** Validates semver per KRN09R3. */
export function assertSemverVersion(version: string): void {
    if (!SEMVER_PATTERN.test(version)) {
        throw new Error(`Invalid capability version (semver required): ${version}`);
    }
}

/**
 * Host applications recognized in the operational runtime context.
 *
 * Distinct from capability IDs (DEC07) — this identifies the active CAD/BIM host,
 * not orchestrator-routable capabilities.
 */
export type ActiveSoftware =
    'rhino' | 'grasshopper' | 'revit' | 'autocad' | 'qgis' | '3ds-max' | 'unknown';

/** Lifecycle status of the current in-session execution slice. */
export type ExecutionStatus = 'idle' | 'running' | 'paused' | 'failed' | 'completed';

/** Active session scope — maps to KRN08 `KRN_CTX-SES`. */
export interface SessionContext {
    readonly sessionId: string;
    readonly startedAt: string;
}

/** Active project scope — maps to KRN08 `KRN_CTX-PROJ`. Operational identity only. */
export interface ProjectContext {
    readonly projectId: string;
    readonly name: string;
    readonly phase?: string;
}

/** Active user scope — maps to KRN08 `KRN_CTX-USER`. */
export interface UserContext {
    readonly userId: string;
    readonly displayName?: string;
}

/**
 * Current execution slice — maps to KRN08 `KRN_CTX-EXEC`.
 * Holds runtime pointers only; durable workflow state belongs to the Workflow Engine.
 */
export interface ExecutionState {
    readonly status: ExecutionStatus;
    readonly taskId?: string;
    readonly updatedAt: string;
}

/**
 * Immutable snapshot of the operational runtime context (working context v1).
 *
 * Boundary: this model is **not** the cognitive PCM ([Context Engine spec](../../../docs/ai/CONTEXT_ENGINE.md))
 * nor durable project memory (MEM01). It holds only active session pointers for kernel propagation.
 */
export interface ContextState {
    readonly session: SessionContext | null;
    readonly project: ProjectContext | null;
    readonly activeSoftware: ActiveSoftware | null;
    readonly user: UserContext | null;
    readonly execution: ExecutionState;
}

/**
 * Incremental patch for {@link ContextEngine.update}.
 *
 * Semantics: `undefined` = leave unchanged; `null` = clear nullable scope.
 */
export interface ContextUpdate {
    readonly session?: SessionContext | null;
    readonly project?: ProjectContext | null;
    readonly activeSoftware?: ActiveSoftware | null;
    readonly user?: UserContext | null;
    readonly execution?: Partial<ExecutionState>;
}

/**
 * In-memory operational context engine (SPR01 foundation).
 *
 * Public surface intentionally minimal: read snapshot + apply patch.
 * Event sourcing, agent scope, and memory handles are extension points for later sprints.
 */
export interface ContextEngine {
    /** Returns the current frozen snapshot. */
    getState(): Readonly<ContextState>;

    /** Applies an incremental patch and returns the new frozen snapshot. */
    update(patch: ContextUpdate): Readonly<ContextState>;
}

import type { ContextEngine, ContextState, ContextUpdate, ExecutionState } from './types.js';

/** Default execution slice for a freshly created engine. */
const IDLE_EXECUTION: ExecutionState = Object.freeze({
    status: 'idle',
    updatedAt: new Date(0).toISOString(),
});

/** Deep-freezes a {@link ContextState} snapshot for external read access. */
function freezeState(state: ContextState): Readonly<ContextState> {
    return Object.freeze({
        session: state.session ? Object.freeze({ ...state.session }) : null,
        project: state.project ? Object.freeze({ ...state.project }) : null,
        activeSoftware: state.activeSoftware,
        user: state.user ? Object.freeze({ ...state.user }) : null,
        execution: Object.freeze({ ...state.execution }),
    });
}

/** Builds the empty operational context used at engine creation. */
function createInitialState(): Readonly<ContextState> {
    return freezeState({
        session: null,
        project: null,
        activeSoftware: null,
        user: null,
        execution: IDLE_EXECUTION,
    });
}

/**
 * Resolves a nullable scope field from a patch.
 * `undefined` preserves the current value; `null` clears it.
 */
function resolveContextField<T>(
    patchValue: T | null | undefined,
    currentValue: T | null,
): T | null {
    return patchValue !== undefined ? patchValue : currentValue;
}

/** Merges a partial execution patch, preserving unspecified fields. */
function mergeExecution(
    current: ExecutionState,
    patch: Partial<ExecutionState> | undefined,
): ExecutionState {
    if (patch === undefined) {
        return current;
    }

    return Object.freeze({
        ...current,
        ...patch,
        updatedAt: patch.updatedAt ?? new Date().toISOString(),
    });
}

/** Applies a {@link ContextUpdate} onto an existing snapshot. */
function applyUpdate(state: Readonly<ContextState>, patch: ContextUpdate): Readonly<ContextState> {
    return freezeState({
        session: resolveContextField(patch.session, state.session),
        project: resolveContextField(patch.project, state.project),
        activeSoftware: resolveContextField(patch.activeSoftware, state.activeSoftware),
        user: resolveContextField(patch.user, state.user),
        execution: mergeExecution(state.execution, patch.execution),
    });
}

/**
 * Creates an in-memory {@link ContextEngine}.
 *
 * @param initial - Optional seed patch applied on top of the default empty context.
 */
export function createContextEngine(initial?: ContextUpdate): ContextEngine {
    let state = initial ? applyUpdate(createInitialState(), initial) : createInitialState();

    return {
        getState(): Readonly<ContextState> {
            return state;
        },
        update(patch: ContextUpdate): Readonly<ContextState> {
            state = applyUpdate(state, patch);
            return state;
        },
    };
}

export class PeAiError extends Error {
    readonly code: string;

    constructor(code: string, message: string) {
        super(message);
        this.name = 'PeAiError';
        this.code = code;
    }
}

export type Result<T, E = PeAiError> =
    { readonly ok: true; readonly value: T } | { readonly ok: false; readonly error: E };

export function ok<T>(value: T): Result<T> {
    return { ok: true, value };
}

export function err<E = PeAiError>(error: E): Result<never, E> {
    return { ok: false, error };
}

export const PLATFORM_NAME = 'PE AI Studio' as const;
export const PLATFORM_VERSION = '0.0.1' as const;

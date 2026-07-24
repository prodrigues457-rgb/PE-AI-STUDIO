export type LogLevel = 'debug' | 'info' | 'warn' | 'error';

export interface LogRecord {
    readonly level: LogLevel;
    readonly message: string;
    readonly timestamp: string;
    readonly meta?: Record<string, unknown>;
}

export interface Logger {
    debug(message: string, meta?: Record<string, unknown>): void;
    info(message: string, meta?: Record<string, unknown>): void;
    warn(message: string, meta?: Record<string, unknown>): void;
    error(message: string, meta?: Record<string, unknown>): void;
}

export interface LoggerOptions {
    readonly level: LogLevel;
    readonly json?: boolean;
    readonly sink?: (record: LogRecord) => void;
}

const LEVEL_ORDER: Record<LogLevel, number> = {
    debug: 10,
    info: 20,
    warn: 30,
    error: 40,
};

export function createLogger(options: LoggerOptions): Logger {
    const sink =
        options.sink ??
        ((record: LogRecord) => {
            const payload = options.json
                ? JSON.stringify(record)
                : `[${record.level}] ${record.message}`;
            console.log(payload);
        });

    const write = (level: LogLevel, message: string, meta?: Record<string, unknown>) => {
        if (LEVEL_ORDER[level] < LEVEL_ORDER[options.level]) {
            return;
        }
        const record: LogRecord = {
            level,
            message,
            timestamp: new Date().toISOString(),
            ...(meta ? { meta } : {}),
        };
        sink(record);
    };

    return {
        debug: (message, meta) => write('debug', message, meta),
        info: (message, meta) => write('info', message, meta),
        warn: (message, meta) => write('warn', message, meta),
        error: (message, meta) => write('error', message, meta),
    };
}

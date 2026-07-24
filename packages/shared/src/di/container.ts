export type ServiceToken<T> = symbol & { readonly __type?: T };

export function createToken<T>(description: string): ServiceToken<T> {
    return Symbol(description) as ServiceToken<T>;
}

export class Container {
    private readonly services = new Map<ServiceToken<unknown>, unknown>();

    register<T>(token: ServiceToken<T>, instance: T): void {
        this.services.set(token as ServiceToken<unknown>, instance);
    }

    resolve<T>(token: ServiceToken<T>): T {
        const instance = this.services.get(token as ServiceToken<unknown>);
        if (instance === undefined) {
            throw new Error(`Service not registered: ${String(token.description)}`);
        }
        return instance as T;
    }

    has<T>(token: ServiceToken<T>): boolean {
        return this.services.has(token as ServiceToken<unknown>);
    }
}

export const ROOT_CONTAINER = new Container();

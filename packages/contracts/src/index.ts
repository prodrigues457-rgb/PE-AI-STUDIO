export const PACKAGE_STATUS = 'bootstrap-stub' as const;

export interface PackageDescriptor {
    readonly id: string;
    readonly status: typeof PACKAGE_STATUS;
}

export function describePackage(id: string): PackageDescriptor {
    return { id, status: PACKAGE_STATUS };
}

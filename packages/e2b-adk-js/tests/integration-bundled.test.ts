import { describe, expect, it, vi } from 'vitest'

// Simulates a bundled app, where ../package.json resolves to the app's own file.
vi.mock('node:module', async (importOriginal) => {
  const actual = await importOriginal<typeof import('node:module')>()
  return {
    ...actual,
    createRequire: () => () => ({ name: 'some-app', version: '9.9.9' }),
  }
})

describe('integration attribution when bundled', () => {
  it("tags e2b-adk-js without the app's version", async () => {
    await import('../src/workspace.js')
    const { ConnectionConfig } = await import('@e2b/code-interpreter')
    const tokens = (new ConnectionConfig().headers?.['User-Agent'] ?? '').split(
      /\s+/,
    )
    expect(tokens).toContain('e2b-adk-js')
    expect(tokens.some((t) => t.includes('9.9.9'))).toBe(false)
  })
})

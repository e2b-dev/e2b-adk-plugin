import { describe, expect, it } from 'vitest'
import { ConnectionConfig } from '@e2b/code-interpreter'
import packageJson from '../package.json' with { type: 'json' }
import '../src/workspace.js'

describe('integration attribution', () => {
  it('tags the User-Agent with e2b-adk-js/<version>', () => {
    const userAgent = new ConnectionConfig().headers?.['User-Agent'] ?? ''
    expect(userAgent.split(/\s+/)).toContain(
      `e2b-adk-js/${packageJson.version}`,
    )
  })
})

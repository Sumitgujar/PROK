import { test } from 'node:test'
import assert from 'node:assert/strict'
import { extractError, formatDate } from '../src/utils/index.ts'

test('shows API detail before transport message', () => {
  assert.equal(extractError({response: {data: {detail: 'Expired'}}, message: '401'}), 'Expired')
  assert.equal(extractError({}, 'Offline'), 'Offline')
})

test('formats ISO dates in the viewer locale', () => {
  const date = new Date('2026-01-02T00:00:00Z')
  assert.equal(formatDate(date.toISOString()), date.toLocaleDateString(undefined,
    { year: 'numeric', month: 'short', day: 'numeric' }))
})

// Supply the T3 Code v0.1.18 handoffBudget module. No transcript or model needed.
// See prompts/12-t3-code.md for the version, assumptions and results.
import assert from 'node:assert/strict'

const decision = 'Decision 7: Sort newest first because people reopen the last item they saved.'

function history(recap) {
  const textAt = new Map([
    [1, 'Build the reading list.'],
    [40, decision],
    [201, 'Hand over the decisions and why.'],
    [202, recap ? decision : 'Ready for review.']
  ])
  return Array.from({ length: 202 }, (_, i) => ({
    itemId: 'm' + String(i + 1).padStart(3, '0'),
    threadId: 'demo',
    providerThreadId: 'p1',
    runId: 'run' + Math.floor(i / 2),
    status: 'completed',
    kind: i % 2 ? 'assistant_message' : 'user_message',
    role: i % 2 ? 'assistant' : 'user',
    compactionCommand: false,
    text: textAt.get(i + 1) ?? String(i).padStart(3, '0') + 'x'.repeat(1021)
  }))
}

export function checkHandoff(module) {
  const results = []
  for (const recap of [false, true]) {
    const messages = history(recap)
    const coverage = module.handoffCoverage({
      threadId: 'demo',
      coveredRunOrdinals: { from: 1, to: 101 },
      items: messages.map(({ itemId: id }) => ({ id }))
    })
    let baseline
    for (const cap of [16000, 32000, 64000]) {
      const budget = module.handoffByteCap(cap)
      const picked = module.selectHistory({ messages, budget, coverage })
      const ids = picked.messages.map(m => m.itemId)
      const found = module.renderHistory(picked.messages, picked.context).includes(decision)
      const bytes = module.historyCost(picked.messages, picked.context)
      assert.equal(budget, 64000)
      assert.ok(bytes <= budget)
      assert.equal(ids.length, 54)
      assert.equal(picked.omittedItems, 148)
      assert.ok(!ids.includes('m040') && ids.includes('m202'))
      assert.equal(found, recap)
      baseline ??= ids
      assert.deepEqual(ids, baseline)
      results.push({ cap, recap, budget, bytes, kept: ids.length, omitted: picked.omittedItems, found })
    }
  }
  return results
}

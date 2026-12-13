// Exact Lesson 42 source under a minimal, offline DOM test harness; not a browser.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const lesson = path.join(__dirname, '../modules/08/lessons/42-guided-build-uat-planning-and-execution');
const original = fs.readFileSync(path.join(lesson, 'resources/01-request-simulator.html.txt'), 'utf8');
const html = fs.readFileSync(path.join(lesson, 'practice/request-simulator.html'), 'utf8');
assert.equal(html.trimEnd(), original.match(/<!doctype html>[\s\S]*?<\/html>/)[0]);
const handlers = new Map();
const elements = Object.fromEntries([...html.matchAll(/id="([^"]+)"/g)].map(([, id]) => [id, {
  addEventListener(event, fn) { handlers.set(`${id}:${event}`, fn); },
}]));
const e = elements;
function resetValues() {
  e.requestType.value = 'Access'; e.reason.value = ''; e.priority.value = 'Normal'; e.approval.checked = false;
}
e.requestForm.reset = resetValues;
resetValues();
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], {
  document: {getElementById(id) { assert.ok(e[id], `Unknown element ${id}`); return e[id]; }},
}, {timeout: 1000});
const cases = [
  ['C01', 'RQ-01', 'New starter needs account', 'Normal', false, 'Accepted', 'Request queued for processing.', 'Accepted', 'Request queued for processing.'],
  ['C02', 'RQ-02', '', 'Normal', false, 'Rejected', 'Business reason is required.', 'Rejected', 'Business reason is required.'],
  ['C03', 'RQ-03', 'Restore access for shift lead', 'Urgent', false, 'Rejected', 'Manager approval is required for urgent requests.', 'Accepted', 'Request queued for processing.'],
];
for (const [id, requirement, reason, priority, approval, expectedStatus, expectedMessage, knownStatus, knownMessage] of cases) {
  handlers.get('resetCase:click')();
  assert.equal(e.snapshot.textContent, 'No submission yet.');
  assert.deepEqual([e.requestType.value, e.reason.value, e.priority.value, e.approval.checked], ['Access', '', 'Normal', false]);
  e.reason.value = reason; e.priority.value = priority; e.approval.checked = approval;
  let prevented = false;
  handlers.get('requestForm:submit')({preventDefault() { prevented = true; }});
  assert.ok(prevented);
  assert.equal(e.snapshot.textContent, [
    'Build: sim-1.0', 'Environment: local browser simulation', 'Request type: Access',
    `Business reason: ${reason || '[blank]'}`, `Priority: ${priority}`, `Manager approval: ${approval ? 'Yes' : 'No'}`,
    `Observed status: ${knownStatus}`, `Observed message: ${knownMessage}`,
  ].join('\n'));
  const matches = knownStatus === expectedStatus && knownMessage === expectedMessage;
  assert.equal(matches, id !== 'C03');
  console.log(JSON.stringify({case: id, requirement, expectedStatus, expectedMessage, observedStatus: knownStatus,
    observedMessage: knownMessage, baselineComparison: matches ? 'PASS' : 'FAIL (deliberate teaching discrepancy)',
    snapshot: e.snapshot.textContent}));
}
console.log('Harness checks passed; real browser/PDF evidence not executed.');

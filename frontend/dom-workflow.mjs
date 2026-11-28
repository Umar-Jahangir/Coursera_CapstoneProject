import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { setTimeout as delay } from 'node:timers/promises';
import { JSDOM } from 'jsdom';

const python = process.env.PYTHON ?? '.venv/bin/python';
const service = spawn(python, ['-m', 'scripts.dom_bridge'], {
  cwd: new URL('..', import.meta.url),
  stdio: ['pipe', 'pipe', 'inherit'],
});
const responses = createInterface({ input: service.stdout });
const pending = new Map();
let requestId = 0;
let serviceError;
function terminateRequests(error) {
  serviceError = error;
  for (const { reject } of pending.values()) reject(error);
  pending.clear();
}
service.once('error', terminateRequests);
service.once('exit', code => terminateRequests(new Error('ASGI bridge exited with ' + code)));

responses.on('line', line => {
  const {id, status, body} = JSON.parse(line);
  const request = pending.get(id);
  assert.ok(request, 'response must match a pending request');
  pending.delete(id);
  request.resolve({ok: status < 400, status, json: async () => JSON.parse(body)});
});

const dom = new JSDOM(readFileSync(new URL('dist/index.html', import.meta.url), 'utf8'), {
  url: 'http://accountops.test/',
  runScripts: 'outside-only',
  pretendToBeVisual: true,
});
const {window} = dom;
const {document} = window;
window.fetch = (path, options = {}) => new Promise((resolve, reject) => {
  if (serviceError) {
    reject(serviceError);
    return;
  }
  const id = ++requestId;
  pending.set(id, {resolve, reject});
  service.stdin.write(JSON.stringify({
    id, path, method: options.method ?? 'GET', headers: options.headers ?? {}, body: options.body,
  }) + '\n');
});

async function waitFor(test, label) {
  const deadline = Date.now() + 6000;
  while (Date.now() < deadline) {
    const result = test();
    if (result) return result;
    if (serviceError) throw serviceError;
    await delay(25);
  }
  throw Error('Timed out waiting for ' + label);
}

const button = (name, root = document) => [...root.querySelectorAll('button')]
  .find(node => node.textContent.trim() === name);
const click = async (name, root) => (await waitFor(() => button(name, root), name)).click();
const labelControl = name => [...document.querySelectorAll('label')]
  .find(label => label.textContent.trim().startsWith(name))?.querySelector('input,select');

async function fill(name, value) {
  const control = await waitFor(() => labelControl(name), name);
  const kind = control.tagName === 'SELECT' ? window.HTMLSelectElement : window.HTMLInputElement;
  Object.getOwnPropertyDescriptor(kind.prototype, 'value').set.call(control, value);
  control.dispatchEvent(new window.Event(kind === window.HTMLSelectElement ? 'change' : 'input', {bubbles: true}));
}

const verifyText = (selector, expected) =>
  waitFor(() => document.querySelector(selector)?.textContent.includes(expected), expected);
const menu = document.querySelector.bind(document, 'nav');

try {
  window.eval(readFileSync(new URL('dist/assets/app.js', import.meta.url), 'utf8'));
  await verifyText('h1', 'Account overview');
  await verifyText('.metric strong', '8');
  console.log('PASS Dashboard renders eight seeded accounts from the API');

  await click('New account');
  await fill('Full name', 'Rowan Workflow');
  await fill('Email address', 'rowan.workflow@example.test');
  await fill('Company', 'Harbor Demonstration');
  await click('Create account');
  await verifyText('.message.success', 'Account created.');
  await verifyText('.metric strong', '9');
  console.log('PASS Registration form creates a persisted account and refreshes totals');

  await click('Accounts', menu());
  await fill('Search accounts', 'Rowan Workflow');
  await click('Rowan Workflow');
  await verifyText('[role="dialog"]', 'Harbor Demonstration');
  await click('Edit account');
  await fill('Company', 'Updated Demonstration');
  await fill('Status', 'pending');
  await click('Save changes');
  await verifyText('tbody', 'Updated Demonstration');
  await fill('Filter by status', 'pending');
  await verifyText('.section-head', '1 matching accounts');
  console.log('PASS Directory search, detail view, edit and status filtering use real API responses');

  await click('Rowan Workflow');
  await click('Deactivate');
  await click('Confirm deactivation');
  await verifyText('.message.success', 'Account deactivated.');
  await fill('Filter by status', 'inactive');
  await verifyText('tbody', 'Rowan Workflow');
  console.log('PASS Deactivation preserves the record and updates the directory');

  await click('Activity', menu());
  await verifyText('tbody', 'Rowan Workflow');
  const events = [...document.querySelectorAll('tbody tr')]
    .filter(row => row.textContent.includes('Rowan Workflow'))
    .map(row => row.cells[0].textContent);
  assert.deepEqual(events, ['deactivated', 'updated', 'created']);
  console.log('PASS Activity view renders three events stored by the independent Activity service');

  await click('API reference', menu());
  await waitFor(() => [...document.querySelectorAll('details code')].some(node =>
    node.textContent === '/api/accounts/{account_id}'), 'OpenAPI account path');
  await click('Service status', menu());
  await verifyText('.service-grid', 'Activity API');
  await verifyText('main', 'Mean duration (ms)');
  console.log('PASS OpenAPI documentation and service telemetry render from live ASGI responses');
} finally {
  window.close();
  service.stdin.end();
}

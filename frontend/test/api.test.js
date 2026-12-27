import test from "node:test";
import assert from "node:assert/strict";
import api, { createTicket, getTickets } from "../src/services/api.js";

// Advance the retry clock without real network requests or long sleeps.
function fakeClock(t) {
  let elapsed = 0;
  t.mock.method(Date, "now", () => elapsed);
  t.mock.method(globalThis, "setTimeout", (resolve, ms) => {
    elapsed += ms;
    resolve();
  });
}

test("temporary browser failures and a startup page recover without a refresh", async (t) => {
  fakeClock(t);
  let attempts = 0;
  t.mock.method(api, "get", async (url, { params }) => {
    assert.equal(url, "/api/tickets");
    assert.deepEqual(params, { limit: 8 });
    attempts++;
    if (attempts === 1) throw Object.assign(new Error("Network Error"), { code: "ERR_NETWORK" });
    if (attempts === 2) return { data: "<html>Starting</html>" };
    if (attempts === 3) throw Object.assign(new Error(), { response: { status: 503 } });
    return { data: { tickets: [{ id: 1 }] } };
  });
  assert.deepEqual(await getTickets({ limit: 8 }), { tickets: [{ id: 1 }] });
  assert.equal(attempts, 4);
  assert.equal(Date.now(), 14000);
});

test("a long outage stops within two minutes and prevents submission", async (t) => {
  fakeClock(t);
  const get = t.mock.method(api, "get", async () => {
    throw Object.assign(new Error(), { code: "ECONNABORTED" });
  });
  const post = t.mock.method(api, "post", () => assert.fail("unexpected submission"));
  await assert.rejects(createTicket({}), /unreachable/);
  assert.ok(get.mock.callCount() > 1 && get.mock.callCount() <= 12);
  assert.ok(Date.now() <= 120000);
  assert.equal(post.mock.callCount(), 0);
});

test("a validation error reaches the caller immediately", async (t) => {
  const error = Object.assign(new Error("Invalid filter"), { response: { status: 422 } });
  const get = t.mock.method(api, "get", async () => { throw error; });
  await assert.rejects(getTickets(), (err) => err === error);
  assert.equal(get.mock.callCount(), 1);
});

test("a missing submission response never triggers a second POST", async (t) => {
  t.mock.method(api, "get", async () => ({ data: { model_loaded: true } }));
  const post = t.mock.method(api, "post", async () => {
    throw Object.assign(new Error(), { code: "ERR_NETWORK" });
  });
  await assert.rejects(createTicket({}), /Check All Tickets/);
  assert.equal(post.mock.callCount(), 1);
});

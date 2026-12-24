# Agentic Pay 2.0 | Governed payment orchestration sandbox

Portfolio demo evolved from the original locally hosted Ollama + mock bank prototype.
Original agent and mock API source are preserved on this branch; the dependency list now pins the web runtime. The web app is an educational simulation
with no real payment rails, credentials or customer funds.

## Run locally

Python 3.12. From the repository root:
```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://localhost:8000, or visit /docs for API details.
Vercel builds the root FastAPI app exported by app.py. If linking the branch through
Vercel Git integration, use the FastAPI preset and install the dependencies in requirements.txt
(the snapshot uses the same web sources and dependency file).

## Architecture
1. Browser reads local simulation state; submits a natural-language request.
2. Planner produces typed intent. Default: deterministic rules, in English and Spanish.
3. Server policy checks currency, amount, funds and high-value threshold.
4. Read operations complete without writes. Every payment requires explicit human approval.
5. Server rechecks execution policy, derives balance from integer cent transactions and checks payment ID.
6. The browser persists the returned simulated ledger; decision traces and evaluations are visible.

The browser is not a trusted server database. Client state, approval flags and IDs can be
manipulated by the browser user, so these checks demonstrate the workflow, not production security.
No authenticated multi-user ledger, cross-device sync, real settlement or compliance claims.
Production architecture would require identity, signed/expiring intents, atomic ledger transactions,
server-owned durable idempotency, transaction monitoring and operational controls.

## Model option (not enabled)
The default production planner does not use paid models or make external model requests.
`gateway.py` is an optional server-only adapter. Before enabling:
- protect the app with authentication and rate limits;
- set a spend budget in Vercel AI Gateway;
- select a verified model ID from the live catalog and set `AI_GATEWAY_MODEL`;
- configure OIDC or `AI_GATEWAY_API_KEY` privately;
- explicitly set `AGENT_PLANNER=gateway`.
No key should be committed. Gateway output is validated against the intent schema, and executable
payment proposals must match deterministic corroboration. Live gateway inference is untested.

## Evaluations
Visit the Evaluations screen or GET /api/evaluations to run the deterministic regression suite
covering intent extraction, limits, missing details, unsafe instructions, insufficient funds,
approval, high-value acknowledgement, and idempotency.
This is not a measurement of hosted LLM quality.

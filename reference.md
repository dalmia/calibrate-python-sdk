# Reference
## Agents
<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L38-L82">verify_connection</a>(...) -> VerifyConnectionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verify an agent's connection and persist the result when successful
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.verify_connection(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — The agent whose connection to verify
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — Model to verify. Omit for a basic connection check. Provide it for a model-specific check before benchmarking that model
    
</dd>
</dl>

<dl>
<dd>

**messages:** `typing.Optional[typing.List[typing.Dict[str, str]]]` — Sample chat messages to send during verification. Omit to use the default probe
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L84-L115">resolve</a>(...) -> ResolveAgentNamesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the IDs for your agents by their names
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.resolve(
    names=[
        "my-agent",
        "support-bot"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**names:** `typing.List[str]` — Agent names to resolve to IDs
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L117-L157">list</a>(...) -> PaginatedResponseAgentSummary</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of all your agents
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring search on `name`. Blank is a no-op
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return. Omit for no limit (all items)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L159-L271">create</a>(...) -> AgentCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an agent to test inside Calibrate or connect your existing agent to Calibrate
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.create(
    name="Support Agent",
    type="agent",
    config={
        "system_prompt": "You are a helpful assistant.",
        "llm": {"model": "google/gemini-3.5-flash-lite"},
        "stt": {"provider": "google"},
        "tts": {"provider": "google"},
        "settings": {"agent_speaks_first": True, "max_assistant_turns": 50}
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Agent name, unique within the workspace
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[AgentCreateType]` 

- `agent`: built inside Calibrate
- `connection`: your existing agent connected to Calibrate
    
</dd>
</dl>

<dl>
<dd>

**interaction_type:** `typing.Optional[AgentCreateInteractionType]` 

What the agent expects in the request body:

- `conversation`: a normal back-and-forth agent, answers within an ongoing conversation. Receives `{"messages": [...]}`
- `general`: a one-shot agent, takes a single plain input and produces a single plain output, no conversation. Receives `{"input": "..."}`
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Agent behavioral config. The keys depend on `type`.

**`type=agent`**, built inside Calibrate:
- `system_prompt`: the agent's instructions
- `llm.model`: `provider/model`, e.g. `openai/gpt-4.1` or `google/gemini-3.5-flash-lite`
- `stt.provider`: `deepgram`, `openai`, `cartesia`, `elevenlabs`, `google`, `sarvam`, or `smallest`
- `tts.provider`: `cartesia`, `openai`, `google`, `elevenlabs`, `sarvam`, or `smallest`
- `settings.agent_speaks_first`, `settings.max_assistant_turns`
- `system_tools.end_call`: let the agent end the call
- `data_extraction_fields`: `[{name, type, description, required}]`
- `knowledge_base.text`: information the agent reads before every reply, added after `system_prompt`. At most 5,000 characters

```json
{
  "system_prompt": "You are a helpful support agent.",
  "llm": {"model": "openai/gpt-4.1"},
  "stt": {"provider": "deepgram"},
  "tts": {"provider": "elevenlabs"},
  "settings": {"agent_speaks_first": true, "max_assistant_turns": 50}
}
```

**`type=connection`**, your own HTTP endpoint:
- `agent_url`: public HTTP(S) endpoint your agent is called at
- `agent_headers`: headers sent on each request, e.g. auth
- `benchmark_provider`: `openrouter` by default. Other values: `openai`, `google`, `anthropic`, `meta-llama`, `mistralai`, `deepseek`, `x-ai`, `cohere`, `qwen`, or `ai21`

```json
{
  "agent_url": "https://api.example.com/agent",
  "agent_headers": {"Authorization": "Bearer <token>"},
  "benchmark_provider": "openrouter"
}
```

**Either type**:
- `traces.scoring.enabled`: whether the traces you send for this agent are scored by its linked evaluators. On unless you set it to `false`. Turning it back on needs at least one linked evaluator that can score traces

```json
{"traces": {"scoring": {"enabled": false}}}
```

- `talk_to_agent.messages_per_day`: how many replies the agent's chat link may give in a day, counted from midnight UTC. From 1 up to `max_chat_replies_per_day` from `GET /org-limits/me`. Omit to use the workspace's `talk_to_agent.default_messages_per_day`

```json
{"talk_to_agent": {"messages_per_day": 50}}
```

Every request Calibrate makes to your endpoint carries the header
`X-Calibrate-Eval: 1`. Read it to tell a test run from a real user, for example
to tag the trace you send back or to skip sending one.

For `type=agent`, omitted keys inherit managed defaults. Omit `config` entirely to use all defaults. For `type=connection`, `config` is stored as-is and must contain `agent_url`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L273-L302">get</a>(...) -> AgentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get one agent by its ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.get(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — The agent to retrieve
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L304-L400">update</a>(...) -> AgentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an agent's configuration
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.update(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — The agent to update
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — New agent name. Omit to leave the name unchanged
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Agent behavioral config. The keys depend on `type`.

**`type=agent`**, built inside Calibrate:
- `system_prompt`: the agent's instructions
- `llm.model`: `provider/model`, e.g. `openai/gpt-4.1` or `google/gemini-3.5-flash-lite`
- `stt.provider`: `deepgram`, `openai`, `cartesia`, `elevenlabs`, `google`, `sarvam`, or `smallest`
- `tts.provider`: `cartesia`, `openai`, `google`, `elevenlabs`, `sarvam`, or `smallest`
- `settings.agent_speaks_first`, `settings.max_assistant_turns`
- `system_tools.end_call`: let the agent end the call
- `data_extraction_fields`: `[{name, type, description, required}]`
- `knowledge_base.text`: information the agent reads before every reply, added after `system_prompt`. At most 5,000 characters

```json
{
  "system_prompt": "You are a helpful support agent.",
  "llm": {"model": "openai/gpt-4.1"},
  "stt": {"provider": "deepgram"},
  "tts": {"provider": "elevenlabs"},
  "settings": {"agent_speaks_first": true, "max_assistant_turns": 50}
}
```

**`type=connection`**, your own HTTP endpoint:
- `agent_url`: public HTTP(S) endpoint your agent is called at
- `agent_headers`: headers sent on each request, e.g. auth
- `benchmark_provider`: `openrouter` by default. Other values: `openai`, `google`, `anthropic`, `meta-llama`, `mistralai`, `deepseek`, `x-ai`, `cohere`, `qwen`, or `ai21`

```json
{
  "agent_url": "https://api.example.com/agent",
  "agent_headers": {"Authorization": "Bearer <token>"},
  "benchmark_provider": "openrouter"
}
```

**Either type**:
- `traces.scoring.enabled`: whether the traces you send for this agent are scored by its linked evaluators. On unless you set it to `false`. Turning it back on needs at least one linked evaluator that can score traces

```json
{"traces": {"scoring": {"enabled": false}}}
```

- `talk_to_agent.messages_per_day`: how many replies the agent's chat link may give in a day, counted from midnight UTC. From 1 up to `max_chat_replies_per_day` from `GET /org-limits/me`. Omit to use the workspace's `talk_to_agent.default_messages_per_day`

```json
{"talk_to_agent": {"messages_per_day": 50}}
```

Every request Calibrate makes to your endpoint carries the header
`X-Calibrate-Eval: 1`. Read it to tell a test run from a real user, for example
to tag the trace you send back or to skip sending one.

Replaces the stored config. Omit to leave unchanged

For `type=connection`, changing `agent_url` or `agent_headers` resets the connection and benchmark verification flags
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L402-L450">list_evaluators</a>(...) -> PaginatedResponseAgentEvaluatorResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List evaluators linked to an agent
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.list_evaluators(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — The agent whose evaluators to list
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring search on `name`. Blank is a no-op
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return. Omit for no limit (all items)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L452-L493">link_evaluators</a>(...) -> EvaluatorLinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Link one or more existing evaluators to an agent, skipping any already linked
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.link_evaluators(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    evaluator_ids=[
        "f47ac10b-58cc-4372-a567-0e02b2c3d479"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — The agent to link the evaluators to
    
</dd>
</dl>

<dl>
<dd>

**evaluator_ids:** `typing.List[str]` — The evaluators to link to the agent. Ones that are already linked are skipped. Each must be one you created or a built-in default
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/calibrate/agents/client.py#L495-L553">update_evaluator_trace_variables</a>(...) -> TraceVariablesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Choose which part of a trace fills each variable of an evaluator
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agents.update_evaluator_trace_variables(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    evaluator_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    trace_variables={
        "key": "value"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — The agent the evaluator is linked to
    
</dd>
</dl>

<dl>
<dd>

**evaluator_uuid:** `str` — The evaluator whose variables to fill
    
</dd>
</dl>

<dl>
<dd>

**trace_variables:** `typing.Dict[str, str]` 

Which part of a trace fills each variable, keyed by variable name. Each value is one of:

- `input`: the trace's input
- `output.response`: the agent's reply
- `output.tool_calls`: the tool calls the agent issued
- `labels`: the trace's labels
- `conversation_id`: the conversation ID sent with the trace
- `message_id`: the message ID sent with the trace
- `feedback.comment`: the comment given by the user along with the feedback for the trace
- `metadata.<key>`: the metadata entry with that key
- `fixed:<value>`: the text after `fixed:`, used unchanged for every trace

Every variable needs a value. Replaces the stored choices, and an empty object clears them
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tests
<details><summary><code>client.tests.<a href="src/calibrate/tests/client.py#L37-L98">bulk_create</a>(...) -> BulkTestUploadResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create many test cases at once and link them to your agents
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate, BulkTestItem
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.tests.bulk_create(
    type="response",
    tests=[
        BulkTestItem(
            name="name",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `BulkTestUploadType` 

What the test judges:

- `response`: judges the generated reply
- `tool_call`: diffs the generated tool calls
- `conversation`: judges the full conversation
- `general`: judges a single plain-text input/output pair with no conversation involved (e.g. summarization, extraction, classification)


Applied to every test in the batch
    
</dd>
</dl>

<dl>
<dd>

**tests:** `typing.List[BulkTestItem]` — Test items to create, at most 500 per request, with names unique within the batch
    
</dd>
</dl>

<dl>
<dd>

**agent_uuids:** `typing.Optional[typing.List[str]]` — IDs of agents to link every created test to. Omit to link none
    
</dd>
</dl>

<dl>
<dd>

**language:** `typing.Optional[str]` — Language written to each test's `config.settings.language`. Omit to leave unset
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tests.<a href="src/calibrate/tests/client.py#L100-L140">list</a>(...) -> PaginatedResponseTestListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all the test cases for your agents
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.tests.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring search on `name`. Blank is a no-op
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return. Omit for no limit (all items)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tests.<a href="src/calibrate/tests/client.py#L142-L256">create</a>(...) -> TestCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a test that runs your agent against a conversation and evaluates its answer quality or the tools it calls
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.tests.create(
    name="name",
    type="response",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Name of the test, unique within the workspace
    
</dd>
</dl>

<dl>
<dd>

**type:** `TestCreateType` 

What the test judges:

- `response`: judges the generated reply
- `tool_call`: diffs the generated tool calls
- `conversation`: judges the full conversation
- `general`: judges a single plain-text input/output pair with no conversation involved (e.g. summarization, extraction, classification)
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[typing.Dict[str, typing.Any]]` 

The calibrate test config.

- `history`: the conversation up to the agent's turn, required for `response` and `conversation` tests and for a `tool_call` test aimed at a conversational agent. Each item is `{role, content}` with `role` one of `user`, `assistant`, `tool`. A `tool` message also carries `tool_call_id` and `name`.
- `input`: a standalone prompt with no conversation around it, required for `general` tests and for a `tool_call` test aimed at a `general` agent. A string, not a conversation.
- `evaluation`: the required `{type, ...}`, where `type` matches the test's `type` below.
- `settings`: an optional object, e.g. `{"language": "en"}`.

A `tool_call` test carries exactly one of `history` or `input`, and which one it carries decides the agent it can be linked to.

`evaluation` by test type:
- `response`: judge the agent's reply, graded by the linked evaluators. `{"type": "response"}`
- `conversation`: append the reply and judge the whole conversation. `{"type": "conversation"}`
- `tool_call`: diff the agent's tool calls against expected ones. Add `tool_calls`, a list of `{tool, arguments, accept_any_arguments?}`.
- `general`: judge a standalone, non-conversational input/output pair, graded by the linked evaluators. `{"type": "general"}`

For `tool_call`, each expected argument value is one of:
- `{"match_type": "exact", "value": <any>}`: must equal `value`
- `{"match_type": "llm_judge", "criteria": "..."}`: judged against the criteria
- `{"match_type": "any"}`: any value, only checks the argument was passed

`response` / `conversation` example:
```json
{
  "history": [{"role": "user", "content": "What is your return policy?"}],
  "evaluation": {"type": "response"},
  "settings": {"language": "en"}
}
```

`tool_call` example, for a conversational agent. Swap `history` for `input` to aim it at a `general` agent:
```json
{
  "history": [{"role": "user", "content": "Book room 101 for tomorrow"}],
  "evaluation": {
    "type": "tool_call",
    "tool_calls": [
      {
        "tool": "book_room",
        "arguments": {
          "room": {"match_type": "exact", "value": "101"},
          "date": {"match_type": "llm_judge", "criteria": "tomorrow's date"}
        },
        "accept_any_arguments": false
      }
    ]
  }
}
```

`general` example:
```json
{
  "input": "Summarize this article: ...",
  "evaluation": {"type": "general"},
  "settings": {"language": "en"}
}
```

Evaluators are linked via the separate `evaluators` field, not inside `config`.

Omit to create the test with no config and fill it in later via update
    
</dd>
</dl>

<dl>
<dd>

**evaluators:** `typing.Optional[typing.List[RoutersTestsEvaluatorRef]]` — Evaluators to link. Used by `response` and `conversation` tests
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tests.<a href="src/calibrate/tests/client.py#L258-L287">get</a>(...) -> TestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get an agent test case by its ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.tests.get(
    test_uuid="b1c2d3e4-f5a6-7890-bcde-f12345678901",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**test_uuid:** `str` — Test to retrieve
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tests.<a href="src/calibrate/tests/client.py#L289-L409">update</a>(...) -> TestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an agent test case
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.tests.update(
    test_uuid="b1c2d3e4-f5a6-7890-bcde-f12345678901",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**test_uuid:** `str` — Test to update
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — New test name. Omit to leave unchanged
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[TestUpdateType]` 

What the test judges:

- `response`: judges the generated reply
- `tool_call`: diffs the generated tool calls
- `conversation`: judges the full conversation
- `general`: judges a single plain-text input/output pair with no conversation involved (e.g. summarization, extraction, classification)


Immutable. Omit it, or send the current value
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[typing.Dict[str, typing.Any]]` 

The calibrate test config.

- `history`: the conversation up to the agent's turn, required for `response` and `conversation` tests and for a `tool_call` test aimed at a conversational agent. Each item is `{role, content}` with `role` one of `user`, `assistant`, `tool`. A `tool` message also carries `tool_call_id` and `name`.
- `input`: a standalone prompt with no conversation around it, required for `general` tests and for a `tool_call` test aimed at a `general` agent. A string, not a conversation.
- `evaluation`: the required `{type, ...}`, where `type` matches the test's `type` below.
- `settings`: an optional object, e.g. `{"language": "en"}`.

A `tool_call` test carries exactly one of `history` or `input`, and which one it carries decides the agent it can be linked to.

`evaluation` by test type:
- `response`: judge the agent's reply, graded by the linked evaluators. `{"type": "response"}`
- `conversation`: append the reply and judge the whole conversation. `{"type": "conversation"}`
- `tool_call`: diff the agent's tool calls against expected ones. Add `tool_calls`, a list of `{tool, arguments, accept_any_arguments?}`.
- `general`: judge a standalone, non-conversational input/output pair, graded by the linked evaluators. `{"type": "general"}`

For `tool_call`, each expected argument value is one of:
- `{"match_type": "exact", "value": <any>}`: must equal `value`
- `{"match_type": "llm_judge", "criteria": "..."}`: judged against the criteria
- `{"match_type": "any"}`: any value, only checks the argument was passed

`response` / `conversation` example:
```json
{
  "history": [{"role": "user", "content": "What is your return policy?"}],
  "evaluation": {"type": "response"},
  "settings": {"language": "en"}
}
```

`tool_call` example, for a conversational agent. Swap `history` for `input` to aim it at a `general` agent:
```json
{
  "history": [{"role": "user", "content": "Book room 101 for tomorrow"}],
  "evaluation": {
    "type": "tool_call",
    "tool_calls": [
      {
        "tool": "book_room",
        "arguments": {
          "room": {"match_type": "exact", "value": "101"},
          "date": {"match_type": "llm_judge", "criteria": "tomorrow's date"}
        },
        "accept_any_arguments": false
      }
    ]
  }
}
```

`general` example:
```json
{
  "input": "Summarize this article: ...",
  "evaluation": {"type": "general"},
  "settings": {"language": "en"}
}
```

Evaluators are linked via the separate `evaluators` field, not inside `config`.

Replaces the stored config. Omit to leave unchanged
    
</dd>
</dl>

<dl>
<dd>

**evaluators:** `typing.Optional[typing.List[RoutersTestsEvaluatorRef]]` — New evaluator links for the test. Omit to leave unchanged. An empty list clears them, except on `conversation` tests, which must keep at least one
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AgentTests
<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L43-L82">link</a>(...) -> AgentTestsCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Link one or more tests to an agent. Tests that are already linked are skipped.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.link(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    test_uuids=[
        "b1c2d3e4-f5a6-7890-bcde-f12345678901"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — Agent to link tests to
    
</dd>
</dl>

<dl>
<dd>

**test_uuids:** `typing.List[str]` — Tests to link. Any that are already linked are skipped
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L84-L140">list_for_agent</a>(...) -> PaginatedResponseTestListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the tests linked to an agent.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.list_for_agent(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — Agent whose linked tests to list
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[typing.List[str]]` — Keep only tests of these types. Repeat the parameter or pass one comma-separated value. Accepts `response`, `tool_call`, `conversation`, `general`
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive search on `name`. Blank is a no-op
    
</dd>
</dl>

<dl>
<dd>

**q_mode:** `typing.Optional[ListForAgentAgentTestsRequestQMode]` — How to match `q` against the searched fields
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return. Omit for no limit (all items)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L142-L211">list_runs_for_agent</a>(...) -> PaginatedResponseAgentTestRunListItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List an agent's test runs with their results
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.list_runs_for_agent(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — Agent whose test runs to list
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[ListRunsForAgentAgentTestsRequestType]` 

Filter by run type. Omit to return both:
- `llm-unit-test`: single runs of an agent's tests
- `llm-benchmark`: multi-model comparisons
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[TaskStatus]` — Filter by run status. Omit for all statuses
    
</dd>
</dl>

<dl>
<dd>

**has_failures:** `typing.Optional[bool]` — Filter by whether a test in the run did not pass. `true` returns only runs with a failing test, `false` only runs that got through every test and passed them all. A run that broke, was stopped, or gave up part way with no failing test is in neither: filter by `status` for those. Omit for both
    
</dd>
</dl>

<dl>
<dd>

**around:** `typing.Optional[str]` — ID of a run to jump to, returning the page that contains it instead of the page at `offset`
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return. Omit for no limit (all items)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L213-L254">bulk_unlink</a>(...) -> AgentTestsBulkUnlinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unlink one or more tests from an agent. Tests that are not linked are skipped.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.bulk_unlink(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    test_uuids=[
        "b1c2d3e4-f5a6-7890-bcde-f12345678901"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — Agent to unlink tests from
    
</dd>
</dl>

<dl>
<dd>

**test_uuids:** `typing.List[str]` — Tests to unlink from the agent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L256-L294">run</a>(...) -> AgentTestRunCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run an agent's linked tests as a background job, returning a task ID to poll.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.run(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — Agent to test
    
</dd>
</dl>

<dl>
<dd>

**test_uuids:** `typing.Optional[typing.List[str]]` — Tests to run. Omit to run all tests linked to the agent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L296-L329">run_batch</a>(...) -> BatchTestRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run agent tests for every agent, or for a selected set.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate, BatchRunRequest
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.run_batch(
    request=BatchRunRequest(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.Optional[BatchRunRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L331-L379">get_run</a>(...) -> TestRunStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Poll a test run for its status and evaluation results.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.get_run(
    task_id="a3b2c1d0-e5f4-3210-abcd-ef1234567890",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_id:** `str` — Test run to poll for status and results
    
</dd>
</dl>

<dl>
<dd>

**only_failed:** `typing.Optional[bool]` — Return only failing test cases. Omit to return every case
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[GetRunAgentTestsRequestMode]` — How much of each test case to return. `full` returns every field of every case. `summary` returns one light row per case, with its ID, name, verdict and short reason, leaving out the conversation, the agent's output and the evaluator verdicts. Read those one case at a time from `GET /agent-tests/run/{task_id}/results/{test_uuid}`
    
</dd>
</dl>

<dl>
<dd>

**compact:** `typing.Optional[bool]` — Return a compact response that omits heavy detail fields (`results.output`, `results.test_case`, `results.judge_results`, `results.reasoning`, `evaluators.output_config`), keeping only the lightweight decision fields. Omit for full detail
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L381-L424">get_run_case</a>(...) -> TestCaseResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the full result of one test case in a run
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.get_run_case(
    task_id="a3b2c1d0-e5f4-3210-abcd-ef1234567890",
    test_uuid="b1c2d3e4-f5a6-7890-bcde-f12345678901",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_id:** `str` — Test run or benchmark the case was run in
    
</dd>
</dl>

<dl>
<dd>

**test_uuid:** `str` — The test whose result to read, as `test_uuid` on the case
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — Which model's answer to read. Required for a benchmark, which runs every test once per model
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L426-L479">benchmark</a>(...) -> AgentTestRunCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run a multi-model benchmark on an agent's linked tests as a background job.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.benchmark(
    agent_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    models=[
        "openai/gpt-4.1",
        "anthropic/claude-sonnet-4"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uuid:** `str` — Agent to benchmark
    
</dd>
</dl>

<dl>
<dd>

**models:** `typing.List[str]` — Model names to benchmark
    
</dd>
</dl>

<dl>
<dd>

**test_uuids:** `typing.Optional[typing.List[str]]` — A subset of the agent's linked tests to benchmark. Each ID must be linked to the agent. Omit to run all linked tests
    
</dd>
</dl>

<dl>
<dd>

**parallel_models:** `typing.Optional[bool]` — How to run the models. `true` runs several at a time, `false` runs each one only after the one before it has finished. Use `false` to keep the load on your own agent down
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_tests.<a href="src/calibrate/agent_tests/client.py#L481-L529">get_benchmark</a>(...) -> BenchmarkStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the results of a benchmark run
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.agent_tests.get_benchmark(
    task_id="a3b2c1d0-e5f4-3210-abcd-ef1234567890",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_id:** `str` — Benchmark run to poll for status and results
    
</dd>
</dl>

<dl>
<dd>

**only_failed:** `typing.Optional[bool]` — Return only failing test cases for each model. Omit to return every case
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[GetBenchmarkAgentTestsRequestMode]` — How much of each test case to return. `full` returns every field of every case. `summary` returns one light row per case, with its ID, name, verdict and short reason, leaving out the conversation, the agent's output and the evaluator verdicts. Read those one case at a time from `GET /agent-tests/run/{task_id}/results/{test_uuid}`
    
</dd>
</dl>

<dl>
<dd>

**compact:** `typing.Optional[bool]` — Return a compact response that omits heavy detail fields (`model_results.test_results`, `evaluators.output_config`), keeping only the lightweight decision fields. Omit for full detail
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluators
<details><summary><code>client.evaluators.<a href="src/calibrate/evaluators/client.py#L40-L100">list</a>(...) -> PaginatedResponseEvaluatorResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List your evaluators
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.evaluators.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**evaluator_type:** `typing.Optional[ListEvaluatorsRequestEvaluatorType]` — Filter by what the evaluator judges. Omit for all types
    
</dd>
</dl>

<dl>
<dd>

**data_type:** `typing.Optional[ListEvaluatorsRequestDataType]` — Filter by modality. Omit for all
    
</dd>
</dl>

<dl>
<dd>

**include_defaults:** `typing.Optional[bool]` — Retained for backward compatibility and no longer filters. Your evaluators, including your editable copies of the defaults, are always returned
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring search on `name`. Blank is a no-op
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return. Omit for no limit (all items)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluators.<a href="src/calibrate/evaluators/client.py#L102-L181">create</a>(...) -> EvaluatorCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an evaluator along with its first version, which is set live
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate, EvaluatorVersionCreate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.evaluators.create(
    name="name",
    version=EvaluatorVersionCreate(
        judge_model="judge_model",
        system_prompt="system_prompt",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Evaluator name, unique within your workspace
    
</dd>
</dl>

<dl>
<dd>

**version:** `EvaluatorVersionCreate` — The evaluator's first version. Set as live when you create the evaluator
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Description. Omit to leave blank
    
</dd>
</dl>

<dl>
<dd>

**evaluator_type:** `typing.Optional[EvaluatorCreateEvaluatorType]` 

What the evaluator judges:

- `tts`: TTS audio
- `stt`: one transcript
- `llm`: a reply with its conversation history
- `llm-general`: a standalone input and output pair
- `conversation`: a full conversation
- `tool-call`: the tool calls an agent made
    
</dd>
</dl>

<dl>
<dd>

**data_type:** `typing.Optional[EvaluatorCreateDataType]` 

The modality the judge reads:

- `text`
- `audio`
    
</dd>
</dl>

<dl>
<dd>

**output_type:** `typing.Optional[EvaluatorCreateOutputType]` 

How the evaluator scores:

- `binary`: pass or fail
- `rating`: a numeric score, using the scale in `output_config`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluators.<a href="src/calibrate/evaluators/client.py#L183-L221">get</a>(...) -> EvaluatorDetailResponseCompact</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get one evaluator with its full version history
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.evaluators.get(
    evaluator_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**evaluator_uuid:** `str` — Evaluator to retrieve
    
</dd>
</dl>

<dl>
<dd>

**compact:** `typing.Optional[bool]` — Return a compact response that omits heavy detail fields (`versions.system_prompt`, `versions.output_config`, `versions.variables`), keeping only the lightweight decision fields. Omit for full detail
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluators.<a href="src/calibrate/evaluators/client.py#L223-L287">create_version</a>(...) -> VersionCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a new version to an evaluator you created
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.evaluators.create_version(
    evaluator_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    judge_model="judge_model",
    system_prompt="system_prompt",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**evaluator_uuid:** `str` — Evaluator to add a version to
    
</dd>
</dl>

<dl>
<dd>

**judge_model:** `str` — The model that runs the judge, named the way its provider does, for example `openai/gpt-4.1` or `anthropic/claude-sonnet-4`
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `str` — Judge system prompt. May contain `{{variable}}` placeholders
    
</dd>
</dl>

<dl>
<dd>

**output_config:** `typing.Optional[OutputConfig]` — The rows of the rating scale, each a number and its label. Required for a `rating` evaluator. For a rating evaluator, give the label for the worst result the lowest number and the label for the best result the highest number. A `binary` evaluator uses the default Correct/Wrong labels unless you set your own
    
</dd>
</dl>

<dl>
<dd>

**variables:** `typing.Optional[typing.List[VariableSpec]]` — Declared prompt variables. Omit if the prompt has none. After the first version the variable names are fixed. You can change a variable's description or default, but not add, remove, or rename one
    
</dd>
</dl>

<dl>
<dd>

**make_live:** `typing.Optional[bool]` — When `true`, immediately point the evaluator's live version at this new version
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Datasets
<details><summary><code>client.datasets.<a href="src/calibrate/datasets/client.py#L33-L72">create</a>(...) -> DatasetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new empty dataset. Add items separately
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.datasets.create(
    name="name",
    dataset_type="stt",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Dataset name, unique within the workspace
    
</dd>
</dl>

<dl>
<dd>

**dataset_type:** `DatasetCreateRequestDatasetType` — `stt` items carry audio + ground-truth text. `tts` items carry text only
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.datasets.<a href="src/calibrate/datasets/client.py#L74-L103">get</a>(...) -> DatasetDetailResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a dataset with all of its items
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.datasets.get(
    dataset_id="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataset_id:** `str` — The dataset to retrieve
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.datasets.<a href="src/calibrate/datasets/client.py#L105-L148">upload_item</a>(...) -> DatasetItemResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add one item to a dataset: a WAV file with its transcript for STT, or only the text for TTS
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.datasets.upload_item(
    dataset_id="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    audio="example_audio",
    text="text",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataset_id:** `str` — The dataset to add the item to
    
</dd>
</dl>

<dl>
<dd>

**text:** `str` — For STT, the ground-truth transcript of the audio. For TTS, the text to synthesize
    
</dd>
</dl>

<dl>
<dd>

**audio:** `typing.Optional[core.File]` — WAV file of the spoken audio, at most 25 MB and 10 minutes long. **Required for STT datasets. Must be omitted for TTS datasets**
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AnnotationTasks
<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L49-L89">list</a>(...) -> PaginatedResponseAnnotationTaskResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List annotation tasks with linked evaluators
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring search on `name`. Blank is a no-op
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return. Omit for no limit (all items)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L91-L144">create</a>(...) -> AnnotationTaskCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an annotation task for annotators to label items against evaluators
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.create(
    name="name",
    type="stt",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Task name, unique within your workspace
    
</dd>
</dl>

<dl>
<dd>

**type:** `AnnotationTaskCreateType` 

Task type. Determines the shape of each item's payload.
- `stt`: judge a transcript on its own
- `llm`: judge one response with its conversation history
- `llm-general`: judge a standalone `input -> output` pair
- `conversation`: judge a full conversation
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — A description for the task. Omit for none
    
</dd>
</dl>

<dl>
<dd>

**evaluator_ids:** `typing.Optional[typing.List[str]]` — IDs of evaluators to link when the task is created, in order. Each must be one you created or a built-in default. Omit to create with no linked evaluators
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L146-L175">get</a>(...) -> AnnotationTaskResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get one annotation task with linked evaluators, items, and labelling jobs
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.get(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Task to retrieve
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L177-L225">set_evaluators</a>(...) -> EvaluatorSetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replace a task's linked evaluators with the given ordered set, linking, unlinking, and reordering as needed
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.set_evaluators(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    evaluator_ids=[
        "f47ac10b-58cc-4372-a567-0e02b2c3d479"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Annotation task to act on
    
</dd>
</dl>

<dl>
<dd>

**evaluator_ids:** `typing.List[str]` — The full ordered set of evaluators the task should end up linked to, in display order. Missing ones are unlinked, new ones are linked, and the order sets their position. Send an empty list to unlink all. A task holding tool-call items always keeps one tool-call evaluator, so Tool call correctness is linked back if none is left. Each must be one you created or a built-in default
    
</dd>
</dl>

<dl>
<dd>

**optional_evaluator_ids:** `typing.Optional[typing.List[str]]` — Which of `evaluator_ids` annotators may leave blank. Applied as a whole set, so an ID left out becomes required again. Optional evaluators do not hold a labelling job back from completing. Omit to leave every evaluator as it is
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L227-L275">add_items</a>(...) -> BulkCreateItemsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk-create annotation items in a task, optionally seeding human annotations
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.add_items(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Annotation task to act on
    
</dd>
</dl>

<dl>
<dd>

**items:** `typing.Optional[typing.List[AnnotationItemPayload]]` — Items to insert. Insertion order is preserved. Send this or `trace_ids`, not both
    
</dd>
</dl>

<dl>
<dd>

**trace_ids:** `typing.Optional[typing.List[str]]` — IDs of the traces to add, one item per trace. An `llm` task takes traces from conversation agents and an `llm-general` task takes traces from basic agents. Send this or `items`, not both
    
</dd>
</dl>

<dl>
<dd>

**annotator_id:** `typing.Optional[str]` — Annotator these initial annotations belong to. Required when any item carries annotations. Not allowed with `trace_ids`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L277-L323">update_items</a>(...) -> BulkUpdateItemsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk-update item payloads in a task
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate, ItemUpdatePayload, ItemPayload
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.update_items(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    updates=[
        ItemUpdatePayload(
            uuid_="f47ac10b-58cc-4372-a567-0e02b2c3d479",
            payload=ItemPayload(
                name="name",
            ),
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Annotation task to act on
    
</dd>
</dl>

<dl>
<dd>

**updates:** `typing.List[ItemUpdatePayload]` — The new payload for each item you're updating. Entries not in this task, or referencing deleted items, are skipped
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L325-L410">create_labelling_jobs</a>(...) -> CreateJobsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assign items to annotators, creating one labelling job per annotator
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.create_labelling_jobs(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    annotator_ids=[
        "f47ac10b-58cc-4372-a567-0e02b2c3d479"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Annotation task to act on
    
</dd>
</dl>

<dl>
<dd>

**annotator_ids:** `typing.List[str]` — Annotator IDs to assign, creating one labelling job for each annotator. Must be in your workspace
    
</dd>
</dl>

<dl>
<dd>

**item_ids:** `typing.Optional[typing.List[str]]` — Item IDs to assign. **Required when `select_all=false`**. Ignored when `select_all=true`
    
</dd>
</dl>

<dl>
<dd>

**select_all:** `typing.Optional[bool]` — When `true`, assign every item in the task and ignore `item_ids`. Set `q` to assign only items whose name matches it
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring filter on `payload.name`. Applies only when `select_all=true`
    
</dd>
</dl>

<dl>
<dd>

**evaluator_ids:** `typing.Optional[typing.List[str]]` — Subset of the task's linked evaluators to show in these jobs. Must be a subset of the current links, an empty list gives a 400. Applies to every annotator's job. Omit (`None`) to snapshot every linked evaluator
    
</dd>
</dl>

<dl>
<dd>

**comments_enabled:** `typing.Optional[bool]` — When `true`, the labelling form lets the annotator leave a comment on each item. Omit to use the workspace's default
    
</dd>
</dl>

<dl>
<dd>

**show_rating_scores:** `typing.Optional[bool]` — When `true`, the labelling form shows the score beside the name of each option on rating evaluators. `false` shows the name only. Omit to use the workspace's default
    
</dd>
</dl>

<dl>
<dd>

**reasoning_mode:** `typing.Optional[CreateJobsRequestReasoningMode]` — How the labelling form treats the reasoning box on each judgement. `optional` shows it, `required` shows it and asks the annotator to fill it in, `hidden` leaves it out. Omit to use the workspace's default
    
</dd>
</dl>

<dl>
<dd>

**evaluator_reasoning_modes:** `typing.Optional[typing.Dict[str, typing.Optional[CreateJobsRequestEvaluatorReasoningModesValue]]]` — Map of evaluator ID to how the labelling form treats the reasoning box for that evaluator, with the same values as `reasoning_mode`. Every ID must be an evaluator on these jobs, otherwise you get a 400. An evaluator left out uses `reasoning_mode`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L412-L474">create_evaluator_run</a>(...) -> EvaluatorRunLaunchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run evaluators on task items as a background job
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate, EvaluatorRunRequestEntry
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.create_evaluator_run(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    evaluators=[
        EvaluatorRunRequestEntry(
            evaluator_id="f47ac10b-58cc-4372-a567-0e02b2c3d479",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Annotation task to act on
    
</dd>
</dl>

<dl>
<dd>

**evaluators:** `typing.List[EvaluatorRunRequestEntry]` — The evaluators to run. Each must be linked to the task. Items that none of the chosen evaluators can judge are left out, and so are evaluators that can judge none of the chosen items, so `item_count` and `evaluator_count` can be lower than what you sent
    
</dd>
</dl>

<dl>
<dd>

**item_ids:** `typing.Optional[typing.List[str]]` — Item IDs to run on. **Required when `select_all=false`**. Ignored when `select_all=true`
    
</dd>
</dl>

<dl>
<dd>

**select_all:** `typing.Optional[bool]` — When `true`, run on every item in the task. Set `q` to run only items whose name matches it
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring filter on `payload.name`. Applies only when `select_all=true`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L476-L511">get_evaluator_run</a>(...) -> EvaluatorRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get one evaluator-run job with results and human-agreement summary
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.get_evaluator_run(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    job_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Annotation task to act on
    
</dd>
</dl>

<dl>
<dd>

**job_uuid:** `str` — The evaluator run to act on
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L513-L566">get_agreement</a>(...) -> TaskAgreementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get human-vs-human and human-vs-evaluator agreement metrics for a task
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.get_agreement(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Annotation task to act on
    
</dd>
</dl>

<dl>
<dd>

**date_field:** `typing.Optional[GetAgreementAnnotationTasksRequestDateField]` 

Which date `start` and `end` apply to:

- `row_added`: when the row was added to the task
- `annotator_answered`: when the annotator first gave the answer in their latest labelling job. Editing does not change this date

Omit to use `row_added`
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[datetime.datetime]` — Return only rows or answers dated at or after this time (ISO 8601). A time with no timezone is read as UTC. Omit for no earliest date
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[datetime.datetime]` — Return only rows or answers dated before this time (ISO 8601). A time with no timezone is read as UTC. Omit for no latest date
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotation_tasks.<a href="src/calibrate/annotation_tasks/client.py#L568-L670">get_summary</a>(...) -> TaskSummaryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a paginated summary table of items, evaluator runs, and human annotations for a task
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotation_tasks.get_summary(
    task_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_uuid:** `str` — Annotation task to act on
    
</dd>
</dl>

<dl>
<dd>

**item_id:** `typing.Optional[str]` — Filter rows to a single item. The full task-wide annotator union is still returned in `annotators`
    
</dd>
</dl>

<dl>
<dd>

**live_only:** `typing.Optional[bool]` — When true, emit only one row for each (item, evaluator) pair using the evaluator's live version. Versions other than the live one that have runs are excluded
    
</dd>
</dl>

<dl>
<dd>

**disagreement_only:** `typing.Optional[bool]` — When true, keep only rows where the evaluator disagreed with at least one annotator
    
</dd>
</dl>

<dl>
<dd>

**date_field:** `typing.Optional[GetSummaryAnnotationTasksRequestDateField]` 

Which date `start` and `end` apply to:

- `row_added`: when the row was added to the task
- `annotator_answered`: when the annotator first gave the answer in their latest labelling job. Editing does not change this date

Omit to use `row_added`
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[datetime.datetime]` — Return only rows or answers dated at or after this time (ISO 8601). A time with no timezone is read as UTC. Omit for no earliest date
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[datetime.datetime]` — Return only rows or answers dated before this time (ISO 8601). A time with no timezone is read as UTC. Omit for no latest date
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring search on `payload.name`. Blank is a no-op
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[str]` — Sort key for the results
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetSummaryAnnotationTasksRequestOrder]` — Sort direction
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**compact:** `typing.Optional[bool]` — Return a compact response that omits heavy detail fields (`rows.payload`, `rows.evaluator_reasoning`, `rows.annotations.reasoning`, `evaluators.versions.system_prompt`, `evaluators.versions.output_config`, `evaluators.versions.variables`, `item_comments`, `cannot_rate_items`), keeping only the lightweight decision fields. Omit for full detail
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Annotators
<details><summary><code>client.annotators.<a href="src/calibrate/annotators/client.py#L30-L54">list</a>() -> typing.List[AnnotatorResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List annotators with job counts and agreement stats
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotators.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotators.<a href="src/calibrate/annotators/client.py#L56-L85">create</a>(...) -> AnnotatorCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an annotator, a human labeller who can be assigned annotation tasks
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotators.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Annotator name, unique within your workspace
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotators.<a href="src/calibrate/annotators/client.py#L87-L125">update</a>(...) -> AnnotatorResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an annotator's name
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.annotators.update(
    annotator_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**annotator_uuid:** `str` — Annotator to update
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — New annotator name, unique within your workspace. Omit to leave unchanged
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Organizations
<details><summary><code>client.organizations.<a href="src/calibrate/organizations/client.py#L26-L50">current</a>() -> CurrentWorkspaceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the workspace your API key belongs to
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.organizations.current()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Traces
<details><summary><code>client.traces.<a href="src/calibrate/traces/client.py#L40-L157">list</a>(...) -> TraceListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List ingested traces, newest first
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.traces.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_id:** `typing.Optional[str]` — Return only traces from this agent
    
</dd>
</dl>

<dl>
<dd>

**conversation_id:** `typing.Optional[str]` — Return only the turns of this conversation. Requires `agent_id`
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Return only traces containing this text in their message ID, conversation ID, conversation history, output, or metadata
    
</dd>
</dl>

<dl>
<dd>

**output_type:** `typing.Optional[ListTracesRequestOutputType]` — Return only traces whose output is of this kind. `response` covers every trace carrying a reply, including one that also issued tool calls. `tool_call` covers traces that only issued tool calls
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.Optional[typing.List[str]]` — Return only traces carrying at least one of these labels. Repeat the parameter for each label
    
</dd>
</dl>

<dl>
<dd>

**score:** `typing.Optional[typing.List[str]]` — Return only traces whose latest scoring run matches this condition. Each is written as `<evaluator ID>:<condition>`, where the condition is `passed`, `failed`, or one of `=`, `!=`, `<`, `<=`, `>`, `>=` followed by a number, such as `>=4`. Repeat the parameter to require every condition at once
    
</dd>
</dl>

<dl>
<dd>

**created_after:** `typing.Optional[datetime.datetime]` — Return only traces created at or after this time (ISO 8601). A time with no timezone is read as UTC. Omit for no earliest date
    
</dd>
</dl>

<dl>
<dd>

**created_before:** `typing.Optional[datetime.datetime]` — Return only traces created before this time (ISO 8601). A time with no timezone is read as UTC. Omit for no latest date
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[ListTracesRequestSource]` 

Return only traces from this source:

- `api`: sent to `POST /traces`
- `chat`: a reply the agent gave on its chat link
    
</dd>
</dl>

<dl>
<dd>

**feedback:** `typing.Optional[ListTracesRequestFeedback]` 

Return only traces with this feedback:

- `correct`: marked correct
- `wrong`: marked wrong
- `any`: marked either way
    
</dd>
</dl>

<dl>
<dd>

**sort_by_evaluator:** `typing.Optional[str]` — Order traces by this evaluator's score on each trace's latest scoring run. Traces this evaluator has not scored come last whichever direction you pick, and an evaluator not linked to the agent counts as having scored none
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[ListTracesRequestSortOrder]` — Whether `sort_by_evaluator` puts the highest scores first or the lowest. Ignored without it
    
</dd>
</dl>

<dl>
<dd>

**include_content:** `typing.Optional[bool]` — Also return each trace's full input, output and metadata. Use `limit` and `offset` to page through them
    
</dd>
</dl>

<dl>
<dd>

**include_score_averages:** `typing.Optional[bool]` — Also return each evaluator's mean score over every matching trace, not just this page. Costs a pass over those traces, so ask for it when the filters change rather than on every page
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before returning results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.traces.<a href="src/calibrate/traces/client.py#L159-L233">create</a>(...) -> TraceIngestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Store a production agent turn and its conversation history for later review
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate, TraceOutput
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.traces.create(
    agent_id="agent_id",
    input="input",
    output=TraceOutput(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_id:** `str` — ID of the agent that produced the turn. Must be an agent in your workspace
    
</dd>
</dl>

<dl>
<dd>

**input:** `TraceIngestInput` — What the agent was given for this turn. For a `general` agent, the standalone prompt as a string. For a `conversation` agent, the history up to the reported output, oldest turn first, in OpenAI chat format
    
</dd>
</dl>

<dl>
<dd>

**output:** `TraceOutput` — What the agent produced for this turn
    
</dd>
</dl>

<dl>
<dd>

**message_id:** `typing.Optional[str]` — Your own ID for the last user message in `input`, stored for reference only. Omit if you have none
    
</dd>
</dl>

<dl>
<dd>

**conversation_id:** `typing.Optional[str]` — Your own ID for the conversation this turn belongs to. Turns sharing it are grouped into one conversation. Omit if you have none
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.List[TraceMetadataEntry]]` — Key-value pairs stored with the trace. Prefer OTel `gen_ai.*` key names where they fit. Omit if you have none
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.Optional[typing.List[str]]` — Your own tags for this turn, such as an environment or a release. Matched exactly when filtering, so keep the spelling stable. Omit if you have none
    
</dd>
</dl>

<dl>
<dd>

**feedback:** `typing.Optional[TraceFeedbackIngest]` — A verdict on the agent's output, if you already have one. Omit if you have none
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.traces.<a href="src/calibrate/traces/client.py#L235-L279">set_feedback</a>(...) -> TraceFeedbackResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set whether the agent's output on a trace was correct, replacing any earlier feedback, or clear it
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from calibrate import Calibrate
from calibrate.environment import CalibrateEnvironment

client = Calibrate(
    api_key="<value>",
    environment=CalibrateEnvironment.DEFAULT,
)

client.traces.set_feedback(
    trace_uuid="f47ac10b-58cc-4372-a567-0e02b2c3d479",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trace_uuid:** `str` — The trace to give feedback on
    
</dd>
</dl>

<dl>
<dd>

**is_correct:** `typing.Optional[bool]` — Whether the agent's output for this turn was correct. `null` clears the feedback
    
</dd>
</dl>

<dl>
<dd>

**comment:** `typing.Optional[str]` — What was right or wrong about the agent's output. Omit if you have none
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>


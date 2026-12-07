# Historical Claude automation: technical reference

The current [side-by-side method](../CLAUDE.md) requires explicit mode/support choices, separate
sessions and observed exchanges before conclusions. Dean requested ChatGPT rather than Claude or
Opus. These scripts remain blocked and are not the current execution route. Their existence does
not provide fresh ChatGPT sessions. Do not use an old simulated-person run to satisfy Guided mode.

The old scored design and role-play remain historical, not an approved replacement for the user's
use case. Existing raw evidence stays unchanged. Local safeguard checks make no model requests.

## Arguments, after explicit authorization

`run_scenario.py` takes the suite directory, scenario ID, entrant ID, new work root, new output
root and optional model ID. It requires `TESTBED_EXPECTED_SKILLS`, a space-separated list of skill
names to check in the actual session log. `TESTBED_INVOKE` remains an optional opening prefix;
record it and use equivalent wording across a pairing. Explicitly unapproved invented personas
are refused. Defaults are not evidence of the model actually used.

`run_session.py` takes named arguments: `--suite`, `--card`, `--coach-id`, exactly one of
`--plugin` or `--skills`, `--opening`, `--work`, `--out`, and `--expected-skills` (one or more skill
names). Optional arguments are `--invoke`, `--model`, `--turns` and `--env K=V ...`. This remains
a synthetic rehearsal tool, not a learning study or a substitute for canon-2.

`judge.py` retains its positional suite/run/scenario/entrant/work arguments, and `observe.py`
retains its session/card/work arguments. Both now check failures and refuse to overwrite evidence.
They remain paused; the old scored judge is not approved for the requested side-by-side.

The date-specific readout generator is retired. It cannot update or create reports. The Markdown
renderer refuses existing output paths; choose a fresh filename for a reviewed document.

## Boundaries and limitations

- The scripts use the installed Claude CLI and inherited authentication. They do not require or
  create an API key. No new model request was made to verify these fixes.
- Coach working folders are created outside repositories; only the requested local skills are
  copied, or the specified plugin is supplied. `--setting-sources project,local` and
  `--strict-mcp-config` are recorded settings, not proof of complete isolation. A future authorized
  run needs a contemporaneous inventory before any stronger isolation claim.
- WebFetch and WebSearch remain disallowed. Bash access is not restricted to the work directory
  by these scripts, and can still perform network/file operations. Do not claim otherwise.
- Apply the entrant's settings. `run_scenario.py` reads its entrant YAML; `run_session.py` receives
  explicit `--env` values. For Jeff's plugin, usage counting must be disabled as its entrant
  file requires. The scripts do not prove that the plugin honored the setting.
- Headless conversations differ from interactive use, and synthetic user prompts can steer
  apparent behavior. Report those limits. Do not infer human learning from role-play.
- Raw process responses are saved before interpretation. Requests contain the exact prompt;
  no full environment dump is saved. Errors stop execution without retry. New run directories
  prevent old evidence from being erased.

The by-hand option is also covered by the review hold. Read
[`../user-story-mapping/README.md`](../user-story-mapping/README.md) for the outstanding task.

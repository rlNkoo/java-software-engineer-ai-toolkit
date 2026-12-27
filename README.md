# Java Software Engineer AI Toolkit

Each toolkit package includes project instructions, [21 skills](#skill-catalog) for Java backend development and [MCP configuration for Context7 and GitHub](#mcp-servers). GitHub Copilot, OpenAI Codex and Claude Code share the same Java conventions, review guidance, references and license files. The Copilot package also includes [four reusable prompts](#copilot-prompts).

## Quick start

1. Download and extract this repository or clone it with Git. Enable **Show hidden files** so you can see names starting with a dot.
2. Open **one** provider folder below. Copy the listed contents directly into the Java project root, alongside `pom.xml`, `build.gradle` or `build.gradle.kts`. For Copilot, reserve `mcp.json` for the [one-time IntelliJ IDEA setup](#intellij-idea-one-time-setup).
3. [Set the credentials](#credentials), then open the project root in your client. Review any trust prompts and [verify both MCP connections](#verify-connections).

| Provider folder | Copy to your Java project root | Example request |
| --- | --- | --- |
| [claude/](claude/) | `.claude/`, [`.mcp.json`](claude/.mcp.json), `CLAUDE.md` | `/refactor-plan Plan how to extract pricing from CartService.` |
| [codex/](codex/) | `.agents/`, `.codex/` (including [`config.toml`](codex/.codex/config.toml)), `AGENTS.md` | `$java-junit Add tests for an empty cart in CartService.` |
| [copilot/](copilot/) | `.github/` for all Copilot clients, plus [`.mcp.json`](copilot/.mcp.json) for CLI and VS Code | `Use java-debugging to explain this stack trace.` |

**Existing projects** — Compare files before copying. Merge instructions, skills and MCP settings by name. Preserve unrelated files such as GitHub Actions workflows and review the diff. Keep one definition per server. Claude Code and Copilot CLI or VS Code share the filename `.mcp.json`. If you use both, keep the Copilot file at the root and add only Claude's `github` entry to the project's local `mcpServers` in `~/.claude.json`.

### Project layout by agent

Keep the paths inside each provider folder intact. For example, `codex/.codex/config.toml` becomes `my-service/.codex/config.toml`.

```text
claude/
├── .claude/           # Rules, skills and toolkit
├── .mcp.json          # Claude Code
└── CLAUDE.md

codex/
├── .agents/           # Skills and toolkit
├── .codex/
│   └── config.toml    # Codex
└── AGENTS.md

copilot/
├── .github/           # Instructions, skills, prompts and toolkit
├── .mcp.json          # Copilot CLI and VS Code
└── mcp.json           # IntelliJ IDEA user settings template
```

**Only need one skill?** Copy its entire directory, including references, into the corresponding skills folder in your project. For example, copy `claude/.claude/skills/java-junit/` to `my-service/.claude/skills/java-junit/`. Keep the applicable licenses and notices from `toolkit/licenses/`. Copying a skill alone leaves out the shared project instructions.

## MCP servers

[Context7 MCP](https://github.com/upstash/context7) looks up current library documentation. The [official GitHub MCP Server](https://github.com/github/github-mcp-server) reads repository files, issues and pull requests. Both use remote HTTP.

### Credentials

- Get a key from the [Context7 dashboard](https://context7.com/dashboard). For Claude Code, Codex, Copilot CLI and VS Code, set `CONTEXT7_API_KEY` in the environment that launches the client.
- For Claude Code and Codex, set `GITHUB_MCP_TOKEN` to a [fine-grained personal access token](https://github.com/settings/personal-access-tokens/new). Select only the repositories you need and grant read-only access to Contents, Issues and Pull requests as needed. IntelliJ IDEA uses the same kind of token in its private settings.
- For Copilot CLI and VS Code, sign in to GitHub. Their shared `.mcp.json` adds only Context7 because both clients provide GitHub MCP.

Use raw values without the `Bearer` prefix. Restart the client after setting variables. For remote workspaces, set them on the host running the client. Never put credentials in the toolkit or a project file.

### Project discovery

The following clients discover the copied configuration automatically. No separate server registration is needed.

| Client | Project file | First use and status check |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/mcp) | `.mcp.json` | Approve the project servers after review. Run `claude mcp list` or open `/mcp`. |
| [OpenAI Codex](https://developers.openai.com/codex/mcp/) | `.codex/config.toml` | Trust the project after review. Run `codex mcp list` and inspect active servers with `/mcp`. |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers) | `.mcp.json` | Trust the repository after review. Keep the [built-in GitHub server's default read-only tools](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-copilot-cli.md). Omit flags that enable additional GitHub tools. Open `/mcp`. |
| [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) | `.mcp.json` | Open the project as the workspace root and use the Copilot agent. In user settings, set both [`github.copilot.chat.githubMcpServer.readonly` and `github.copilot.chat.githubMcpServer.enabled`](https://code.visualstudio.com/updates/v1_107) to `true`. Run **MCP: List Servers** and check the agent tool picker. |

### IntelliJ IDEA one-time setup

[GitHub Copilot in IntelliJ IDEA](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/set-up-the-github-mcp-server) uses a user-level `mcp.json`. Copying it into a project does not configure the plugin. Each Java project only needs the `.github/` folder.

1. Sign in to Copilot, open Copilot Chat in Agent mode and select **Configure your MCP server → Add MCP Tools**.
2. Merge the `servers` entries from [copilot/mcp.json](copilot/mcp.json) into the private file opened by the plugin. Keep unrelated entries.
3. In that private file only, replace `YOUR_CONTEXT7_API_KEY` and `YOUR_GITHUB_MCP_TOKEN` with the Context7 key and read-only GitHub token. Leave the existing `Bearer ` prefixes in place.
4. Save and reopen the tool picker. Check that Context7 and GitHub each appear once.

### Verify connections

Claude Code, Codex and IntelliJ IDEA request [GitHub read-only mode](https://github.com/github/github-mcp-server/blob/main/docs/server-configuration.md) with `X-MCP-Readonly`. In every client, confirm that GitHub MCP appears once and exposes no write tools. This restriction applies only to MCP and leaves shell and other agent permissions unchanged.

Parsing the files and listing servers check syntax and discovery. To verify live access, run both requests in your client and inspect the actual MCP tool calls and results.

- `Use Context7 to find the Spring Boot documentation for @SpringBootTest and cite the source.`
- `Use GitHub MCP to list the root directory of OWNER/REPO.` Substitute a repository your account or token can read.

## Writing a task

Copy the [prompt template](PROMPT_TEMPLATE.md) into your chat to describe the task, constraints and verification steps. It includes a completed Java refactoring example. Skip sections you don't need.

### Request a code review

| Agent | Example request |
| --- | --- |
| GitHub Copilot | `Use code-review-excellence to review the current diff in TransactionService. Separate blocking issues from suggestions.` |
| OpenAI Codex | `$code-review-excellence Review the staged changes for validation regressions and missing tests. Cite file names and line numbers.` |
| Claude Code | `/code-review-excellence Review the changes to TransactionService and its tests. Flag edge cases and suggest specific fixes.` |

## Skill catalog

Each skill links to its instructions in the Codex package. The Copilot and Claude Code copies are identical.

### Java and Spring development

| Skill | What it does |
| --- | --- |
| [`java-development`](codex/.agents/skills/java-development/SKILL.md) | Covers everyday Java work, from Maven and Gradle builds to error handling, logging, concurrency and packaging. It tailors language features to the project's JDK. |
| [`java-springboot`](codex/.agents/skills/java-springboot/SKILL.md) | Helps add or review features in an existing Spring Boot 3 or 4 application, including REST endpoints, validation, configuration and messaging. |
| [`spring-security`](codex/.agents/skills/spring-security/SKILL.md) | Guides authentication and authorization in Spring Security 6 and 7. It covers filter chains, method permissions, OAuth2, JWTs and MockMvc security tests. |
| [`java-upgrade`](codex/.agents/skills/java-upgrade/SKILL.md) | Reads the build configuration to identify the current JDK and guides upgrades from Java 11 to 17, 17 to 21 or 21 to 25. |

### Persistence and databases

| Skill | What it does |
| --- | --- |
| [`java-hibernate-jpa`](codex/.agents/skills/java-hibernate-jpa/SKILL.md) | Reviews entity mappings and queries for issues such as N+1 selects, lazy loading failures and incorrect cascades. It also covers batching, pagination and locking. |
| [`supabase-postgres-best-practices`](codex/.agents/skills/supabase-postgres-best-practices/SKILL.md) | Guides PostgreSQL schema design, migrations, indexing and row-level security on any host. It also helps interpret query plans and investigate slow queries or lock contention. |
| [`redis-core`](codex/.agents/skills/redis-core/SKILL.md) | Helps choose Redis data types based on how the application reads and writes data, and design consistent key names. Try `Use redis-core to compare hashes and JSON for shopping carts and suggest keys for each tenant.` |

### Testing

| Skill | What it does |
| --- | --- |
| [`java-junit`](codex/.agents/skills/java-junit/SKILL.md) | Helps write and fix JUnit 5 or 6 unit tests with AssertJ and Mockito. It covers parameterized tests and ways to make time-dependent or randomized tests repeatable. |
| [`spring-boot-testing`](codex/.agents/skills/spring-boot-testing/SKILL.md) | Helps choose between testing a slice of a Spring Boot application and loading the full application context. It also covers mock beans and connecting tests to containerized services. |
| [`java-testcontainers`](codex/.agents/skills/java-testcontainers/SKILL.md) | Guides integration tests with Testcontainers 2.x, including container lifecycles, readiness checks, networking and CI setup. |

### Debugging and performance

| Skill | What it does |
| --- | --- |
| [`java-debugging`](codex/.agents/skills/java-debugging/SKILL.md) | Helps trace exceptions, incorrect results and failing tests back to the responsible code. It explains how to read stack traces, attach a debugger and set breakpoints. |
| [`java-diagnostics`](codex/.agents/skills/java-diagnostics/SKILL.md) | Investigates JVM symptoms such as high CPU usage, memory growth, deadlocks and long garbage collection pauses. It helps select and interpret evidence from thread dumps, GC logs and Java Flight Recorder. |

### Planning, review and delivery

| Skill | What it does |
| --- | --- |
| [`refactor-plan`](codex/.agents/skills/refactor-plan/SKILL.md) | Inspects the affected code, proposes a sequence of changes across files and waits for confirmation before editing. |
| [`microservices-patterns`](codex/.agents/skills/microservices-patterns/SKILL.md) | Helps define service boundaries, choose between synchronous calls and events, and plan for partial failures. Try `Use microservices-patterns to plan how to extract payments from checkout and handle failed charges.` |
| [`code-review-excellence`](codex/.agents/skills/code-review-excellence/SKILL.md) | Guides a review from the purpose of a change through its design, implementation and tests. It separates blocking issues from optional suggestions and helps explain how to address each finding. |
| [`security-review`](codex/.agents/skills/security-review/SKILL.md) | Traces data through the application to identify potential security issues such as missing access checks, injection risks and exposed secrets. |
| [`verification-before-completion`](codex/.agents/skills/verification-before-completion/SKILL.md) | Requires the agent to run relevant checks and inspect their output before claiming that a fix works or tests pass. |
| [`devops-rollout-plan`](codex/.agents/skills/devops-rollout-plan/SKILL.md) | Drafts a deployment plan with preflight checks, rollout steps, signals to monitor, rollback instructions and communication points. |

### Engineering and communication styles

| Skill | What it does |
| --- | --- |
| [`ponytail`](codex/.agents/skills/ponytail/SKILL.md) | Favors the smallest maintainable change that solves the task. It encourages reuse of existing code and avoids unnecessary dependencies and abstractions. |
| [`caveman`](codex/.agents/skills/caveman/SKILL.md) | Puts the answer first and keeps explanations brief while preserving technical details. |
| [`i-have-adhd`](codex/.agents/skills/i-have-adhd/SKILL.md) | Starts with the next action, breaks work into numbered steps and summarizes progress across turns. |

The project instructions prefer Ponytail by default. To change the response format, ask for `Caveman mode` or `Use i-have-adhd`, one at a time. To switch back, say `normal mode` for Caveman or `stop adhd mode` for I Have ADHD, or start a fresh chat.

## Copilot prompts

| Prompt | Purpose |
| --- | --- |
| [java-docs](copilot/.github/prompts/java-docs.prompt.md) | Write Javadoc for Java types and members. |
| [java-refactoring-extract-method](copilot/.github/prompts/java-refactoring-extract-method.prompt.md) | Move a block of Java code into a separate method. |
| [java-refactoring-remove-parameter](copilot/.github/prompts/java-refactoring-remove-parameter.prompt.md) | Remove a method parameter and update callers. |
| [create-architectural-decision-record](copilot/.github/prompts/create-architectural-decision-record.prompt.md) | Document the context, decision and consequences in an architecture decision record (ADR). |

## Setup and troubleshooting

- **Missing skills in IntelliJ IDEA?** Enable GitHub Copilot, open the project root and check Copilot Chat → Settings → Customizations. Start a new chat in agent mode. If an item is missing, check the plugin version and organization settings or attach the relevant Markdown file manually. Changing the model in Copilot keeps you in Copilot.
- **Duplicate skills?** Copilot can discover skills in other agents' directories. Check for duplicate copies under `.github/skills/`, `.agents/skills/` and `.claude/skills/`.
- **Missing tools or references?** Copying the files requires no installer. Running checks may require a JDK, Maven, Gradle, Docker or PostgreSQL. Some Spring guides mention optional project creation and migration skills outside this collection.
- **Using the examples in Java?** `redis-core` uses Jedis and Python. Check which data types your Redis server and client support. `microservices-patterns` uses Python examples. Adapt the patterns to your project's existing Java and Spring Boot versions.

Match examples to your project's Java, Spring and test library versions. Review commands before running them and remove sensitive data from logs and stack traces before sharing.

See the skill documentation for [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [OpenAI Codex](https://developers.openai.com/codex/skills/) and [Claude Code](https://code.claude.com/docs/en/skills).

## Sources

[Awesome Copilot](https://github.com/github/awesome-copilot) provides the Java, Spring, security review, refactoring and rollout skills, as well as the Copilot prompts. The remaining skills come from the following projects.

| Skill | Source |
| --- | --- |
| `code-review-excellence` | [Seth Hobson's developer-essentials skill](https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/code-review-excellence) |
| `microservices-patterns` | [Seth Hobson's backend-development skill](https://github.com/wshobson/agents/tree/main/plugins/backend-development/skills/microservices-patterns) |
| `redis-core` | [Redis Agent Skills](https://github.com/redis/agent-skills/tree/main/skills/redis-core) |
| `verification-before-completion` | [Superpowers](https://github.com/obra/superpowers) |
| `supabase-postgres-best-practices` | [Supabase Agent Skills](https://github.com/supabase/agent-skills) |
| `ponytail` | [Dietrich Gebert](https://github.com/DietrichGebert/ponytail) |
| `caveman` | [Julius Brussee](https://github.com/JuliusBrussee/caveman) |
| `i-have-adhd` | [Ayoub Ghriss](https://github.com/ayghri/i-have-adhd) |

## License

Original contributions by rlNkoo are licensed under the [MIT License](LICENSE). Third-party skills, prompts and excerpts retain their respective licenses. See [third-party notices](THIRD_PARTY_LICENSES.md) for attribution and license details. Keep the included licenses and notices with redistributed copies.

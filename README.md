# Java Software Engineer AI Toolkit

Each toolkit package includes project instructions, [21 skills](#skill-catalog) for Java backend development and [MCP configuration for Context7 and GitHub](#mcp-servers). GitHub Copilot, OpenAI Codex and Claude Code share the same Java conventions, review guidance, references and license files. The Copilot package also includes [four reusable prompts](#copilot-prompts).

## Quick start

1. Download and extract this repository or clone it with Git. Enable **Show hidden files** in your file manager so you can see folders that start with a dot.
2. Choose **one** package below. Open its folder and copy the listed items directly into your Java project root, alongside `pom.xml`, `build.gradle` or `build.gradle.kts`.
3. Choose your client's configuration from the package's `mcp/` folder. Follow the [MCP setup instructions](#mcp-servers) to connect Context7 and GitHub and verify both connections.
4. Open the Java project in your agent, start a new chat and try the example for your package.

| Agent | Open in this repository | Copy to your project root | Example request |
| --- | --- | --- | --- |
| GitHub Copilot | [copilot/](copilot/) | The entire `.github/` folder | `Use java-debugging to explain this stack trace.` |
| OpenAI Codex | [codex/](codex/) | `AGENTS.md` and the entire `.agents/` folder | `$java-junit Add tests for an empty cart in CartService.` |
| Claude Code | [claude/](claude/) | `CLAUDE.md` and the entire `.claude/` folder | `/refactor-plan Plan how to extract pricing from CartService.` |

**Already have agent instructions, skills or MCP settings?** Compare files before copying. Merge instructions and MCP settings, check for skills with matching names and keep unrelated files such as GitHub Actions workflows. Review the resulting diff.

**Only need one skill?** Copy its entire directory, including any references, into the corresponding skills folder in your project. For example, copy `claude/.claude/skills/java-junit/` to `my-service/.claude/skills/java-junit/`. Keep the applicable license and notice files from the package's `toolkit/licenses/` directory. Copying a skill alone leaves out the shared project instructions.

### Project layout by agent

Choose the layout for your agent. Each example shows the same Maven project after setup, with one sample skill. The comments identify the MCP file to use from this repository.

```text
# GitHub Copilot
my-service/
├── pom.xml
├── src/
├── .mcp.json                         # CLI and VS Code only, from copilot/mcp/.mcp.json
└── .github/
    ├── copilot-instructions.md
    ├── instructions/java.instructions.md
    ├── prompts/java-docs.prompt.md
    ├── skills/java-junit/SKILL.md
    └── toolkit/

# GitHub Copilot in IntelliJ IDEA uses the same .github/ folder.
# Merge copilot/mcp/mcp.json into the plugin's private mcp.json outside the project.

# OpenAI Codex
my-service/
├── pom.xml
├── src/
├── AGENTS.md
├── .codex/
│   └── config.toml                   # From codex/mcp/config.toml
└── .agents/
    ├── skills/java-junit/SKILL.md
    └── toolkit/
        ├── java.md
        ├── review.md
        └── licenses/

# Claude Code
my-service/
├── pom.xml
├── src/
├── CLAUDE.md
├── .mcp.json                         # From claude/mcp/.mcp.json
└── .claude/
    ├── rules/java.md
    ├── skills/java-junit/SKILL.md
    └── toolkit/
```

Each `toolkit/` folder includes `review.md` and `licenses/`. Copy the full package folders listed in the table above to include all skills, references and prompts.

### MCP servers

[Context7 MCP](https://github.com/upstash/context7) looks up current library documentation. The [official GitHub MCP Server](https://github.com/github/github-mcp-server) reads repository files, issues and pull requests. Both use remote HTTP.

#### Credentials

- Get a key from the [Context7 dashboard](https://context7.com/dashboard). Set `CONTEXT7_API_KEY` in the environment that launches your client.
- For Claude Code and Codex, set `GITHUB_MCP_TOKEN` to a [fine-grained personal access token](https://github.com/settings/personal-access-tokens/new). Select only the repositories you need and grant read-only permissions for Contents, Issues and Pull requests as needed.
- Copilot CLI and VS Code use your GitHub sign-in. IntelliJ IDEA uses both token values in a private settings file as described below.

Use raw token values without the `Bearer` prefix. Restart the client after setting variables. For remote workspaces, set them on the host running the client. Never commit credentials.

#### Install and verify

Choose the configuration for your client. Merge entries into existing files and keep only one definition per server. If you use Claude Code and Copilot CLI or VS Code together, keep the shared Copilot `.mcp.json` at the project root. Add only the Claude file's `github` entry to the project's local `mcpServers` in `~/.claude.json`.

| Client | Installation and authentication | Check in the client |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/mcp) | Copy [claude/mcp/.mcp.json](claude/mcp/.mcp.json) to the project root. Start Claude Code with both variables set and approve the project servers. | Run `claude mcp list` or open `/mcp` to check both servers. |
| [OpenAI Codex](https://developers.openai.com/codex/mcp/) | Copy [codex/mcp/config.toml](codex/mcp/config.toml) to `.codex/config.toml` in a trusted project or merge it into `~/.codex/config.toml`. Start Codex with both variables set. | Run `codex mcp list` to check registration and `/mcp` in Codex to inspect active servers. |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers) | Copy [copilot/mcp/.mcp.json](copilot/mcp/.mcp.json) to the project root. Sign in and trust the folder after review. Keep the [built-in GitHub server's default read-only tools](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-copilot-cli.md) and omit flags that enable additional GitHub tools. | Open `/mcp` and check for Context7 and one GitHub server. |
| [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) | Use the same project-root [copilot/mcp/.mcp.json](copilot/mcp/.mcp.json) with the Copilot agent. Sign in and set both [built-in GitHub settings](https://code.visualstudio.com/updates/v1_107) `github.copilot.chat.githubMcpServer.readonly` and `github.copilot.chat.githubMcpServer.enabled` to `true`. | Run **MCP: List Servers** from the Command Palette and check the agent tool picker for Context7 and GitHub. |
| [GitHub Copilot in IntelliJ IDEA](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/set-up-the-github-mcp-server) | Sign in, open Copilot Chat in Agent mode and choose **Configure your MCP server → Add MCP Tools**. Merge [copilot/mcp/mcp.json](copilot/mcp/mcp.json) into the private `mcp.json` opened by the plugin. Replace `YOUR_CONTEXT7_API_KEY` and `YOUR_GITHUB_MCP_TOKEN` there with the key and read-only token. | Save, reopen the tool picker and check both servers and their tools. |

The shared Copilot file adds only Context7 to avoid duplicating GitHub. The Claude Code, Codex and IntelliJ configurations request [GitHub read-only mode](https://github.com/github/github-mcp-server/blob/main/docs/server-configuration.md) with `X-MCP-Readonly`. Verify that GitHub MCP exposes no write tools. This restriction applies only to MCP, leaving shell and other agent permissions unchanged.

**Live verification** requires successful tool calls. Parsing a file or listing configured servers alone cannot confirm authentication. In each client, try both requests and inspect the tool results.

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

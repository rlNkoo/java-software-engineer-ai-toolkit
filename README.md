# java-ai-toolkit

Project-local guidance for maintaining Java backends with GitHub Copilot, OpenAI Codex and Claude Code. The toolkit ships 18 upstream skills. A normal installation exposes 11. No Java application, plugin runtime, account or API key is required to install it.

## Install into an existing project

Cloning this repository separately does **not** make its skills available in another repository. From the toolkit checkout, point the installer at the trusted project root. Use Python 3.11+ (`py` on Windows if needed). Installation is offline and uses the standard library.

```sh
python scripts/install.py --provider copilot --target ../orders --dry-run
python scripts/install.py --provider copilot --target ../orders
python scripts/install.py --provider codex --target ../billing
python scripts/install.py --provider claude --target ../payments
python scripts/install.py --provider all --target ../shared-service
```

Choose **one** command per project. Review the diff before sharing files with your team. Use the installer instead of copying bundles over each other. It accounts for overlapping discovery paths, shared instructions, license notices and ownership in one operation.

| Runtime | Project configuration | How to use it |
| --- | --- | --- |
| [GitHub Copilot](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | `.github/copilot-instructions.md`, `.github/instructions/java.instructions.md`, `.github/skills/`, `.github/prompts/*.prompt.md` | Use agent mode for skills. Select a prompt file in chat or reference its contents manually. |
| [OpenAI Codex](https://developers.openai.com/codex/skills/) | [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/), `.agents/skills/` | Start in the project and try `$java-debugging`. Check for closer instructions and AGENTS.override.md. |
| [Claude Code](https://code.claude.com/docs/en/skills) | [CLAUDE.md and scoped rules](https://code.claude.com/docs/en/memory), `.claude/rules/java.md`, `.claude/skills/` | In a new session try `/java-debugging`. Check project trust and settings if rules aren't loaded. |
| Combined | All three instruction sets, Copilot prompts, **one** skill tree in `.agents/skills/` | Codex and Copilot can discover it. Claude gets an index in CLAUDE.md for explicit file reads. Use standalone Claude for native slash commands. |

[Copilot scans three project locations](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) including Codex and Claude skill paths. Installing both native trees would give it duplicates. There is no assumed Claude discovery of `.agents/skills`. In combined mode ask Claude to read `.agents/skills/java-debugging/SKILL.md` and only the reference needed for the exception.

### IntelliJ IDEA

1. Enable the GitHub Copilot plugin, sign in under your organization's policy and open the target repository as the workspace.
2. Install with `--provider copilot` above. Open a new Copilot Chat session. In current versions use settings → Customizations to inspect workspace instructions, skills and prompts. Check [JetBrains support](https://docs.github.com/en/copilot/reference/custom-instructions-support) and [prompt files](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-files).
3. Open a Java file, select agent mode and ask “Use java-debugging to trace this sanitized exception to its first application frame. Show a reproduction before editing.” Check the references and proposed commands.
4. Plugin versions, modes and organization policy affect discovery, prompt variables and tools. If a picker or interpolation is missing, attach the specific Markdown file or paste its body and supply the inputs explicitly. Inline completion may lack chat context.

The runtime reads project configuration. Choosing an OpenAI or Claude model in Copilot still runs Copilot. Native Codex and Claude Code need their own sessions. Personal skills (such as `~/.agents/skills` or `~/.claude/skills`) have wider scope. This installer has no global mode. Check personal and nested project directories separately for conflicts.

### What gets loaded

Root instructions set short safety and compatibility rules. Java rules are path-scoped for Copilot and Claude and linked for Codex. The review checklist is linked for use on demand. A skill supplies a workflow and optional references. Runtimes can use names and descriptions to decide which body to load, then consult supporting files as needed. Metadata still consumes context. Discovery, truncation and invocation differ across clients. A profile controls availability, never guarantees invocation.

Prompts are manually selected tasks. Custom agents define separate roles and tool access. MCP connects external tools or data. Hooks run on events. No custom agents, MCP configuration, hooks, proxies, daemons or telemetry are installed.

## Profiles and selection

| Profile | Count | Intended use |
| --- | ---: | --- |
| [default](profiles/default.yaml) | 11 | Modern Spring service maintenance, unit and slice tests, review, debugging and verification |
| [legacy-java](profiles/legacy-java.yaml) | 7 | Java 8/11, Spring 5, Boot 2, Maven, JUnit 4. Preserve javax, runner and dependency constraints. |
| [modern-java](profiles/modern-java.yaml) | 13 | Java 21/25, Boot 3/4, Jupiter, containers and deliberate JDK upgrades |
| [enterprise](profiles/enterprise.yaml) | 9 | Mixed versions. Review access controls, dependency risk, transaction integrity, audit evidence and rollback before change. |
| [cloud-native](profiles/cloud-native.yaml) | 13 | Modern microservices, Kafka, containers, PostgreSQL, tests and rollout planning |

```sh
python scripts/install.py --provider copilot --profile enterprise --target ../bank
python scripts/install.py --provider copilot --profile legacy-java --target ../legacy
python scripts/install.py --provider claude --profile modern-java --communication caveman --target ../api
python scripts/install.py --provider codex --skill ponytail --skill java-development --target ../worker
```

Repeated `--skill` selects the exact set instead of a profile. Omit a skill to deactivate it, preview the new selection with `--dry-run`, then repeat with `--sync` to remove obsolete files or replace changed managed content. The same procedure switches providers. Unchanged installations are idempotent. Explicit selection can include incompatible tools, so check the build first.

**Ponytail** is preferred in every profile. Reuse existing code and keep the change small. Use refactor-plan for substantial cross-file work only. Require evidence before claiming success. **Caveman** gives terse answers. **I Have ADHD** gives action-first, numbered guidance (`--communication i-have-adhd`). Both styles are opt-in and mutually exclusive. Ask for the chosen mode explicitly. These skills can persist within a session. Say “normal mode” or start a fresh session to stop. Client support for explicit-only invocation varies. Leave both uninstalled if style must never change automatically. Never infer a diagnosis or lose findings, implementation details or test evidence.

## Catalog

“All” means the three standalone layouts above. “Static” means source, metadata and risk review only. No provider execution, performance benchmark or guarantee of technical correctness is implied.

| Skill | Category | Description | Upstream Source | License | Supported Providers | Review Status |
| --- | --- | --- | --- | --- | --- | --- |
| java-development | Java | Match JDK, wrappers and dependency conventions. Plain Java, CI examples use GitHub Actions | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/java-development) | MIT | All | Static |
| java-springboot | Spring | REST, configuration, messaging and caching. Boot 3/4 only | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/java-springboot) | MIT | All | Static |
| java-hibernate-jpa | Data | Mapping, transactions and N+1 diagnosis. Check javax versus jakarta and provider version | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/java-hibernate-jpa) | MIT | All | Static |
| spring-security | Security | Filter chains, permissions and CSRF tests. Security 6/7 on Boot 3/4 | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/spring-security) | MIT | All | Static |
| java-junit | Testing | Jupiter assertions, Mockito and deterministic fixtures. JUnit 5/6 only | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/java-junit) | MIT | All | Static |
| spring-boot-testing | Testing | Select slices and Spring integration boundaries. Check Boot minor and mock annotations | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/spring-boot-testing) | MIT | All | Static |
| java-testcontainers | Testing | Container lifecycle and readiness outside Spring. Testcontainers 2.x and Jupiter, requires container runtime | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/java-testcontainers) | MIT | All | Static |
| java-diagnostics | JVM | Distinguish CPU, GC, thread and heap problems. JDK flags vary, dumps can expose data | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/java-diagnostics) | MIT | All | Static |
| java-upgrade | Migration | Stage JDK migrations with per-release checks. 11 through 25, ignore optional CLI installs | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/java-upgrade) | MIT | All | Static |
| security-review | Review | Trace trust boundaries and prioritize findings. Redact every secret, verify advisories independently | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/security-review) | MIT | All | Static |
| devops-rollout-plan | Delivery | Specify rollback criteria and health signals. Planning only, no deployment authority | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/devops-rollout-plan) | MIT | All | Static |
| java-debugging | Debugging | Reproduce defects and interpret JVM stack traces. Local debugging only by default | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/java-debugging) | MIT | All | Static |
| refactor-plan | Planning | Sequence cross-file edits and verification. Explicit complex refactors, waits for approval | [GitHub and Awesome Copilot contributors](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74/skills/refactor-plan) | MIT | All | Static |
| verification-before-completion | Quality | Require fresh evidence for completion claims. Run only approved checks | [Jesse Vincent](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion) | MIT | All | Static |
| supabase-postgres-best-practices | Data | Target SQL plans, locks, indexes and RLS. Check extensions and Postgres version | [Supabase](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices) | MIT | All | Static |
| ponytail | Engineering | Prefer reuse and small changes. Session style, keep required evidence | [Dietrich Gebert](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail) | MIT | All | Static |
| caveman | Communication | Offer terse technical answers. Standalone voice only, no aliases or proxy | [Julius Brussee](https://github.com/JuliusBrussee/caveman/tree/95227c7c981aa64e97c2398cb3d704e2612fe4b7/skills/caveman) | Apache-2.0 | All | Static |
| i-have-adhd | Communication | Put the next action first. Explicit choice only, no medical inference | [Ayoub Ghriss](https://github.com/ayghri/i-have-adhd/tree/658a9d0ff51e087300d864d8fa3569426337f997/skills/i-have-adhd) | MIT | All | Static |

## Selection decisions

All 20 proposed names existed at review on 2026-12-24. Sixteen were retained and two alternatives added. The lock links every entry to its source, revision, license and supporting files.

| Omitted Superpowers candidate | Decision |
| --- | --- |
| systematic-debugging | Replaced by java-debugging. It covers reproducible hypothesis testing, stack traces and IntelliJ without the TDD cross-reference, Bash helper or npm example. |
| test-driven-development | Its unconditional delete-and-restart language is risky in an existing working tree. Use the included testing skills and a failing regression test where applicable. |
| writing-plans | Replaced by refactor-plan for risky multi-file changes. Avoid required execution skills, worktree assumptions and routine commit steps. Feature planning stays lightweight. |
| requesting-code-review | Requires dispatching a reviewer subagent. Use the imported general review checklist and security-review locally. No automatic delegation. |

We compared public GitHub activity, maintainer identity, licensing and documentation with [skills.sh adoption signals](https://skills.sh/github/awesome-copilot). All six repositories showed December 2026 activity. Repository activity does not establish individual maintenance. Java Spring Boot and JUnit have visible registry adoption. Counts change and were not used as quality scores. [Trail of Bits](https://github.com/trailofbits/skills) offers more specialized audits, [Anthropic](https://github.com/anthropics/skills) includes browser testing and document workflows, and [OpenAI plugins](https://github.com/openai/plugins) includes service integrations. None justified extra tooling for these gaps. We declined create-implementation-plan's rigid autonomous format and review-and-refactor's broad edit scope.

Selection favored standalone text, version checks, narrow triggers and reference files over large always-loaded workflows. Unit tests, Spring slices and container lifecycle solve different problems. Runtime symptoms go to diagnostics, reproducible exceptions to debugging. The PostgreSQL description is broad, so it stays outside default. Upstream examples and self-reported evaluations, including Caveman's small output-length experiment, do not establish Java correctness or cross-client reliability. No comparable per-skill benchmark was established.

## Instructions, prompts and coverage

[Instructions](instructions/) contain a short local safety adapter and attributed Awesome Copilot excerpts for Java naming, Spring injection/configuration/services and general code review (clean code, architecture, tests, security and database queries). [Prompts](prompts/) contains four historical Awesome Copilot tasks for Javadoc, Extract Method, Remove Parameter and architecture decision records. Limit refactoring requests to selected code and verify callers, overrides and binary compatibility. Supply the decision title, context, options and stakeholders for an ADR. Check output paths and never invent authors. For Codex and Claude reference a prompt body from the toolkit manually. Current Awesome Copilot no longer has the old prompts directory. Redundant workflows and tools with broad access were excluded.

Examples for the target project

- “Plan an idempotent payment endpoint. Identify the module's JDK and Boot versions, transaction boundary and duplicate-request tests. Wait before editing.”
- “Review this diff against .java-ai-toolkit/review.md. Rank findings by impact and cite file and line. Redact secrets.”
- “Reproduce this Java 8 bug using the existing JUnit 4 runner. Keep Maven and Spring versions unchanged.”
- “Use java-diagnostics to propose low-impact local checks for this latency spike. Don't collect dumps.”

Java 8, 11, 17, 21 and 25 require checking release flags, toolchains and deployed runtime per module. Match Maven or Gradle wrappers. Boot 3/4 examples can depend on specific minors. Boot 4 testing examples may target JUnit 6. Verify Mockito, Jupiter, Testcontainers and Hibernate versions independently. No dedicated Boot 2, Spring Framework 5, JUnit 4, Java 8 migration or complete Spring migration guide is included. Respect existing APIs even when a skill suggests newer ones.

Spring references touch REST, Kafka, caching and service boundaries. Redis operations, Kafka administration, distributed architecture, Docker hardening, Kubernetes operations, GitLab CI authoring, Fortify and SonarQube remediation lack dedicated coverage. Use approved local runbooks and scanner evidence. Rollout guidance is for planning. No scanner, cluster or pipeline integration is installed.

## Safety and troubleshooting

- Inspect the target and ownership record before sync. The installer checks file hashes, refuses edited managed files, reports unmanaged collisions and preflights project skill roots. It cannot police user-level, nested or third-party configuration. Run with exclusive access to a trusted checkout. An interrupted multi-file write may require manual reconciliation.
- For existing instructions use `--keep-existing` to leave them untouched and unowned. Compare against generated files and merge safety rules manually. Repeat this flag on reinstall. Existing prompts or conflicting skill names must be reconciled separately. Keep `.java-ai-toolkit/managed.json` with its files. Review any unexpected changes to it.
- Treat skill text as advice. Optional commands in java-upgrade mention npm and external plugins. Skip them. Build wrappers, test containers and scanners may execute project code, download dependencies or access networks. Debug attach, profilers, heap dumps, logs and SQL can reveal confidential information or change state. Require authorization, isolate tests, redact evidence and check current advisories. Never submit private data to external tools. Enforce policy with runtime permissions and approved environments.
- If discovery fails, verify the workspace root, installed profile, session refresh and runtime. For stale versions compare the lock before changing files. A clean validation checks structure and bytes, not whether an agent followed guidance.

## Repository maintenance

`skills/` contains canonical skill content. `skills-lock.yaml` and `profiles/*.yaml` use JSON syntax, a YAML subset. `templates/` supplies provider adapters. `scripts/` installs, checks and validates. `tests/` uses temporary projects. `dist/{copilot,codex,claude}/` is ignored generated output for the default profile.

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s tests -v
python scripts/validate.py --generate
python scripts/update.py --check
```

Only maintainers need PyYAML. GitLab CI runs validation, tests and generation without an upstream refresh. The optional update check queries public GitHub repository heads and never applies updates. An archive difference is expected. See [CONTRIBUTING](CONTRIBUTING.md) for reviewing, replacing and retiring skills and [third-party notices](THIRD_PARTY_LICENSES.md) for provenance and adaptations.

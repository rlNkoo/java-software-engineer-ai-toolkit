# Java Software Engineer AI Toolkit

Portable Java backend guidance for GitHub Copilot, OpenAI Codex and Claude Code. Each package includes **18 upstream skills**, concise instructions and license notices. Copilot also includes four reusable prompts.

## Quick start

1. Open a package below in your local checkout or extracted repository ZIP. Show hidden files.
2. Copy **its contents** into the Java project root, alongside `pom.xml` or `build.gradle`. Include the entire hidden folder. No scripts, network, symlinks or extra software are needed to copy.
3. If a file already exists, compare it first. Keep team rules, merge relevant guidance and skip identical files. Never replace a whole existing folder. Start a new agent session.

| Package | Copy | Try in chat |
| --- | --- | --- |
| [Copilot](dist/copilot/) | `.github/` including instructions, prompts, skills and toolkit notices | “Use java-debugging to explain this sanitized stack trace before editing.” |
| [Codex](dist/codex/) | `AGENTS.md` and `.agents/` | `$java-junit` followed by a test request |
| [Claude Code](dist/claude/) | `CLAUDE.md` and `.claude/` | `/refactor-plan` followed by a multi-file change |

**IntelliJ IDEA** — Enable GitHub Copilot, open the target root, then select Copilot Chat → Settings → Customizations. Check workspace files and use agent mode. To document a class, select it and choose the `java-docs` prompt. If unavailable, attach the specific file or paste its body and provide missing inputs. Plugin version, mode and organization settings affect support. See [JetBrains instructions](https://docs.github.com/en/copilot/reference/custom-instructions-support) and [Copilot customization](https://docs.github.com/en/copilot/reference/customization-cheat-sheet).

**Instructions** guide the project or matching Java files. **Skills** supply task-specific workflows and references. **Prompts** are manually selected tasks for Javadoc, Extract Method, Remove Parameter and architecture decisions. Selecting an OpenAI or Claude model in Copilot still runs Copilot. The other runtimes read their own project files.

### Multiple agents

Use one full package per project by default. [Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) can also discover [Codex](https://developers.openai.com/codex/skills/) or [Claude Code](https://code.claude.com/docs/en/skills) skills. For either pairing, copy the native Codex or Claude package first, then merge the Copilot folder **excluding** `.github/skills/`. Keep its other files.

Codex and Claude use different native roots. Installing both trees can cause duplicates in Copilot. For all three, keep one tree and ask the remaining agent to read the chosen SKILL.md by path. This is manual access. Check personal skills, nested project rules, [AGENTS.md overrides](https://developers.openai.com/codex/guides/agents-md/) and [Claude rules](https://code.claude.com/docs/en/memory) if guidance is missing or repeated.

## Optional installer

From this checkout use Python 3.11+ (Windows can use `py`). Installation is offline and standard-library only.

```sh
python scripts/install.py --provider copilot --target ../orders --dry-run
python scripts/install.py --provider copilot --target ../orders
python scripts/install.py --provider codex --target ../billing
python scripts/install.py --provider claude --profile modern-java --target ../api
python scripts/install.py --provider copilot --profile legacy-java --target ../legacy
```

Omit `--profile` for all 18. The installer only adds missing files. It skips identical content and stops on conflicts. Use `--keep-existing` to skip differing instruction files and merge them manually. Review old files yourself when switching profiles or upgrading. A smaller profile does not remove previously installed skills.

| Optional profile | Skills | Intended use |
| --- | ---: | --- |
| [default](profiles/default.yaml) | 13 | General Java, modern Spring, testing, security and debugging |
| [legacy-java](profiles/legacy-java.yaml) | 9 | Java 8/11, Spring 5, Boot 2, Maven and JUnit 4 maintenance |
| [modern-java](profiles/modern-java.yaml) | 15 | Java 17/21/25, Boot 3/4, Jupiter, Testcontainers and migrations |

Always match the module's actual build. Boot 3/4, Security 6/7, Jupiter and Testcontainers 2 examples can be incompatible with earlier releases. Legacy guidance relies on existing project tests and APIs.

## Behavior

Every package and profile prefers **Ponytail** for small, maintainable changes. Both communication skills are installed. Ask for “Caveman mode” for concise technical answers or “Use i-have-adhd” for numbered next steps. Choose one at a time. Say “normal mode” or start a new session to reset.

The original I Have ADHD text assumes a diagnosis. Treat it solely as a formatting preference. Its upstream controls require explicit invocation in Codex (`$i-have-adhd`) and Claude (`/i-have-adhd`). Caveman can trigger on requests like “be brief”. The instructions request explicit activation, but automatic selection cannot be ruled out across clients.

## Catalog

| Source | Skills |
| --- | --- |
| [Awesome Copilot](https://github.com/github/awesome-copilot) | `java-development`, `java-springboot`, `java-hibernate-jpa`, `spring-security`, `java-junit`, `spring-boot-testing`, `java-testcontainers`, `java-debugging`, `java-diagnostics`, `java-upgrade`, `security-review`, `devops-rollout-plan`, `refactor-plan` |
| [Superpowers](https://github.com/obra/superpowers) | `verification-before-completion` |
| [Supabase](https://github.com/supabase/agent-skills) | `supabase-postgres-best-practices` |
| [Dietrich Gebert](https://github.com/DietrichGebert/ponytail) | `ponytail` |
| [Julius Brussee](https://github.com/JuliusBrussee/caveman) | `caveman` |
| [Ayoub Ghriss](https://github.com/ayghri/i-have-adhd) | `i-have-adhd` |

Java, Spring, testing and verification examples may run project builds with a JDK and Maven or Gradle. Container tests need Docker or a compatible engine. Debugging and diagnostics mention JDK tools, profilers and port forwarding. SQL examples may need PostgreSQL. Upgrade and security guides include optional CLI, plugin and package commands. Review commands before use. Never expose private logs, dumps or credentials. No hooks, proxies, MCP servers or services are installed.

## Maintenance

Keep [licenses and attribution](THIRD_PARTY_LICENSES.md) with copies. Update only after reviewing the upstream diff, license, references and commands. Copy approved files into `skills/`, update the corresponding commit, supporting files and SHA-256 values in [skills-lock.yaml](skills-lock.yaml), then regenerate and review the diff. Source keys may cover multiple skills. Never edit `dist/` independently.

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py --generate
python scripts/validate.py
python -m unittest discover -s tests -v
```

PyYAML is for maintainer checks only. These checks cover files, copying and installation. Agent discovery and execution require separate runtime testing.

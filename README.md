# Java Software Engineer AI Toolkit

Three independent, ready-to-copy configurations for Java backend development. Each contains the same 18 skills, project instructions, references and licenses. Copilot also includes four prompts for Javadoc, refactoring and architecture decisions.

## Install by copying

Show hidden files. Copy the **contents of one directory** into your Java project root, next to the build files. Copying needs no extra tools or network access.

| Agent | Copy | Try in a new chat |
| --- | --- | --- |
| [GitHub Copilot](copilot/) | The entire `.github/` folder | “Use java-debugging to explain this stack trace.” |
| [OpenAI Codex](codex/) | `AGENTS.md` and `.agents/` | `$java-junit` followed by a test request |
| [Claude Code](claude/) | `CLAUDE.md` and `.claude/` | `/refactor-plan` followed by a proposed change |

**Existing project:** Compare files before copying. Merge relevant instructions into team guidance, keep unrelated files and skip identical copies. Check for skills with the same name before adding a directory. Review the resulting diff.

**IntelliJ IDEA:** Enable GitHub Copilot, open the project root and check Copilot Chat → Settings → Customizations. Start a new chat in agent mode. If an item is missing, check the plugin version and organization settings or attach the relevant Markdown file manually. Selecting a different model inside Copilot does not switch agent runtimes.

## Behavior

- **Ponytail** is the preferred engineering approach. Ask “Use Ponytail” to emphasize small, maintainable changes.
- **Caveman** gives concise technical answers. Ask for “Caveman mode”.
- **I Have ADHD** gives numbered next steps. Ask for “Use i-have-adhd”, or invoke `$i-have-adhd` in Codex or `/i-have-adhd` in Claude Code. This is a formatting choice.

Request one communication style at a time. Say “normal mode” or start a fresh session to reset. Explicit-only activation varies by client. Caveman can also trigger on “be brief”.

## Skills and sources

| Upstream | Skills |
| --- | --- |
| [Awesome Copilot](https://github.com/github/awesome-copilot) | `java-development`, `java-springboot`, `java-hibernate-jpa`, `spring-security`, `java-junit`, `spring-boot-testing`, `java-testcontainers`, `java-diagnostics`, `java-upgrade`, `security-review`, `devops-rollout-plan`, `java-debugging`, `refactor-plan` |
| [Superpowers](https://github.com/obra/superpowers) | `verification-before-completion` |
| [Supabase](https://github.com/supabase/agent-skills) | `supabase-postgres-best-practices` |
| [Dietrich Gebert](https://github.com/DietrichGebert/ponytail) | `ponytail` |
| [Julius Brussee](https://github.com/JuliusBrussee/caveman) | `caveman` |
| [Ayoub Ghriss](https://github.com/ayghri/i-have-adhd) | `i-have-adhd` |

## Compatibility and updates

Use a compatible agent version. [Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) can also discover [Codex](https://developers.openai.com/codex/skills/) and [Claude Code](https://code.claude.com/docs/en/skills) skill directories. Combining packages can cause duplicate discovery. Some Spring guides mention optional project-creation and migration skills outside this collection. Match Java, Spring and test APIs to the project. Running checks may require a JDK, Maven, Gradle, Docker or PostgreSQL. Review commands before use and redact private data.

To update a skill, check the pinned source in [skills-lock.yaml](skills-lock.yaml). Review the upstream changes and license, then copy the entire reviewed skill directory into **all three packages**. Compare the copies and update the commit, references, checksums and [third-party notices](THIRD_PARTY_LICENSES.md). Keep the included license files with each copy.

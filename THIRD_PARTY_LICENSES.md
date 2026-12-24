# Third-party notices

[The lock](skills-lock.yaml) records source keys, exact commits, original paths, maintainers, excerpt ranges and SHA-256 digests. The [catalog](README.md#catalog) links to the original directories. The installer distributes applicable license texts under `.java-ai-toolkit/licenses/`. Keep them with redistributed copies.

| Source | Attribution | License |
| --- | --- | --- |
| [Awesome Copilot](https://github.com/github/awesome-copilot/tree/72b50b3a8e3730d0d4f715cb8202740894414f74) | GitHub, Inc. and contributors | [MIT](licenses/awesome-copilot/LICENSE) |
| [Awesome Copilot archive](https://github.com/github/awesome-copilot/tree/750dff407bae99afda14bae0e83f47824f3f7f98) | GitHub, Inc. and contributors | [MIT](licenses/archive/LICENSE) |
| [Superpowers](https://github.com/obra/superpowers) | Jesse Vincent | [MIT](licenses/superpowers/LICENSE) |
| [Agent Skills](https://github.com/supabase/agent-skills) | Supabase | [MIT](licenses/agent-skills/LICENSE) |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Dietrich Gebert | [MIT](licenses/ponytail/LICENSE) |
| [Caveman](https://github.com/JuliusBrussee/caveman) | Julius Brussee | [Apache-2.0](licenses/caveman/LICENSE), [NOTICE](licenses/caveman/NOTICE), [historical MIT](licenses/caveman/LICENSE-MIT) |
| [I Have ADHD](https://github.com/ayghri/i-have-adhd) | Ayoub Ghriss | [MIT](licenses/i-have-adhd/LICENSE) |

## Scope and adaptations

- Original SKILL.md files and required references are retained. The standalone Caveman skill excludes its optional plugin README with links to sibling modes. Its alias modes, hooks, proxy and engine are unavailable. The upstream NOTICE is preserved in full even where it describes components outside this distribution.
- I Have ADHD includes upstream Codex UI metadata. The unrelated Gemini configuration is omitted. Rendered copies rephrase the descriptive prefix and opening, and omit the generalized reading assumptions before the rules. The canonical file is unchanged.
- Awesome Copilot Java naming and the four prompt files come from the historical revision. Spring and generic review excerpts use the newer revision. Instruction headings and bullets are selected verbatim with blank lines between sections. Provider adapters add context and scope. The local core is separate.
- Generated Copilot prompts use only the upstream Markdown body, dropping historical agent, title, description and tool headers. This avoids preset tool requests. Some prompts retain input placeholders. Optional cross-references in Spring guides to separate project generators and migration skills are informational only.
- PyYAML is a development dependency, not vendored. No upstream endorsement is implied.

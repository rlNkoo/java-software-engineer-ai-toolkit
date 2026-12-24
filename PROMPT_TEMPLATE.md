# Prompt template

Use this template manually. Copy it into your agent's chat and replace the placeholders with details from your project. For simple tasks, omit any sections that do not apply.

## Template

```markdown
# Task

[What should be done?]

## Context

[Relevant project information, current behavior, files or technologies.]

## Requirements

- [Requirement 1]
- [Requirement 2]

## Constraints

- [Requirement or restriction]

## Expected Result

[What should the final result look like?]

## Verification

[How should the result be verified?]
```

## Example

```markdown
# Task

Refactor the TransactionService class.

## Context

Java 21, Spring Boot 3, PostgreSQL.
The service contains duplicated validation logic.

## Requirements

- Remove duplicated logic.
- Improve readability and maintainability.
- Update unit tests.

## Constraints

- Preserve existing business logic.
- Do not change public API contracts.
- Do not introduce new dependencies.

## Expected Result

Refactored implementation with updated unit tests.

## Verification

Run the relevant Maven tests and report the results.
```

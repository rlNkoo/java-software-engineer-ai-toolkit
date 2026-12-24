# Maintaining java-ai-toolkit

Keep the catalog at or below 20 unique upstream skills, including dependencies. Do not write substitutes or import plugins wholesale. Keep communication options out of profiles. Use English for project documentation.

## Review a change

1. Run `python scripts/update.py --check` to compare pinned commits to public default branch heads. It sends repository identifiers to GitHub, reads no project data and writes nothing. A different head may have no relevant changes. Rate limiting or network failures are errors. No token is required.
2. Review the upstream commit diff, author, activity, license, notices, adoption signals, evaluation evidence and maintenance history. Check supported versions, overlap, context cost, references, embedded commands, external data transfers, hooks, tool permissions and injection risks. Reject opaque binaries, unapproved execution or mandatory plugin dependencies.
3. Obtain explicit maintainer approval for the exact revision before importing. Copy reviewed files from the pinned tree without executing them. Verify bytes against upstream Git blobs. A source key pins all associated resources. Refresh them together or introduce another pinned source key. Preserve license and notice files.
4. Update `skills-lock.yaml` manually. Match the directory name and frontmatter. List every supporting file relative to the skill. Record excerpt ranges as one-based inclusive lines. Calculate each reviewed digest using `python -c "import hashlib,pathlib,sys; print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())" FILE`. Never blindly regenerate checksums over unknown files.
5. For removal, retire references in profiles, catalog, lock and documentation, then remove the retired directory and any unused source notices. For replacement, count the outgoing skill first and document the alternative and its trade-offs. Keep upstream adaptations confined to rendering and record them in the notices.
6. In a clean checkout run the README validation, test and generation commands. Inspect generated files and test an existing project fixture with dry-run and conflicts. Keep generated output out of Git. Require normal GitLab merge review before distribution.

## Downstream changes

Preview the desired complete selection with `--dry-run`. Review CREATE, UPDATE and REMOVE lines, then approve changes with `--sync`. To uninstall completely, review the paths and hashes in `.java-ai-toolkit/managed.json`, remove only unchanged owned files, then remove the record. Preserve independent edits, team instructions and unrelated directories. Do not delete entire provider directories.

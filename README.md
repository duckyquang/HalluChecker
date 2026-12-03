# HalluChecker

A simple hallucination checker for research papers. You give it a `.tex` file, it pulls out the references with a parser we write ourselves (no parsing library), and checks each one against OpenAlex using our own verification algorithm to flag citations that look made up.

## Checkpoints

- [ ] 1. Read a `.tex` file and return its content
- [ ] 2. Build our own parser to extract the references from the `.tex` content
- [ ] 3. Look up each reference on OpenAlex
- [ ] 4. Build our own verification algorithm to decide if a reference is real or hallucinated
- [ ] 5. Put it all together in a CLI that takes a `.tex` file and reports the results
- [ ] 6. Build a frontend to replace the CLI

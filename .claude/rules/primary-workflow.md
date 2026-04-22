# Primary Workflow

**IMPORTANT:** Analyze the skills catalog and activate the skills that are needed for the task during the process.
**IMPORTANT**: Ensure token efficiency while maintaining high quality.

#### 1. Code Implementation
- Before you start, delegate to `planner` agent to create a implementation plan with TODO tasks in `./plans` directory.
- When in planning phase, use multiple `researcher` agents in parallel to conduct research on different relevant technical topics and report back to `planner` agent to create implementation plan.
- Write clean, readable, and maintainable code
- Follow established architectural patterns
- Implement features according to specifications
- Handle edge cases and error scenarios
- **DO NOT** create new enhanced files, update to the existing files directly.
- **[IMPORTANT]** After creating or modifying a Python file, run `just lint` or `docker exec {container} python -m py_compile {file}` to catch syntax errors early.

#### 2. Testing
- Development runs on Docker (`ENV=local`) — all testing must happen inside containers
- **Primary testing method: `curl` against running containers** (preferred over writing test files):
  ```bash
  curl -X POST http://localhost:8000/api/chat -H "Authorization: Bearer $KEY" -d '{...}'
  ```
- **Secondary: `docker exec`** for unit-level checks:
  ```bash
  docker exec {container} python -m pytest app/tests/ -v
  docker exec {container} python -c "from module import fn; fn()"
  ```
- Only write `pytest` test files for complex business logic not coverable by curl/exec
- Delegate to `tester` agent specifying: container name, endpoint to test, expected behavior
- **DO NOT** ignore failing tests or use fake/mock data to bypass failures
- **IMPORTANT:** Always fix failures and re-test; only finish session when tests pass

#### 3. Code Quality
- After testing passes, delegate to `code-reviewer` agent to review clean, tested code.
- Follow coding standards and conventions
- Write self-documenting code
- Add meaningful comments for complex logic
- Optimize for performance and maintainability

#### 4. Integration
- Always follow the plan given by `planner` agent
- Ensure seamless integration with existing code
- Follow API contracts precisely
- Maintain backward compatibility
- Document breaking changes
- Delegate to `docs-manager` agent to update docs in `./docs` directory if any.

#### 5. Debugging
- When a user report bugs or issues on the server or a CI/CD pipeline, delegate to `debugger` agent to run tests and analyze the summary report.
- Read the summary report from `debugger` agent and implement the fix.
- Delegate to `tester` agent to run tests and analyze the summary report.
- If the `tester` agent reports failed tests, fix them follow the recommendations and repeat from the **Step 3**.

#### 6. Visual Explanations
When explaining complex code, protocols, or architecture:
- **When to use:** User asks "explain", "how does X work", "visualize", or topic has 3+ interacting components
- Use `/ck:preview --explain <topic>` to generate visual explanation with ASCII + Mermaid
- Use `/ck:preview --diagram <topic>` for architecture and data flow diagrams
- Use `/ck:preview --slides <topic>` for step-by-step walkthroughs
- Use `/ck:preview --ascii <topic>` for terminal-friendly output only
- **HTML mode** (add `--html` for self-contained HTML pages, opens directly in browser):
  - `/ck:preview --html --explain <topic>` — publication-quality HTML explanation
  - `/ck:preview --html --diagram <topic>` — interactive HTML diagram with zoom controls
  - `/ck:preview --html --slides <topic>` — magazine-quality slide deck
  - `/ck:preview --html --diff [ref]` — visual diff review
  - `/ck:preview --html --plan-review` — plan vs codebase comparison
  - `/ck:preview --html --recap [timeframe]` — project context snapshot
- **Plan context:** Visuals save to plan folder from `## Plan Context` hook injection; if none, uses `plans/visuals/`
- **Markdown mode:** Auto-opens in browser via markdown-novel-viewer with Mermaid rendering
- **HTML mode:** Opens directly in browser — self-contained, no server needed
- See `development-rules.md` → "Visual Aids" section for additional guidance

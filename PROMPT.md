# Prompt for an AI Agent: Create a GitHub Repository for an Internal Amazon Bedrock Prompting Education Module

You are an expert technical curriculum designer, senior software engineer, and developer educator.

Your task is to create a **complete GitHub repository** for an internal education module that teaches software engineers how prompting and Bedrock runtime inference have evolved, and how to use the **Amazon Bedrock runtime client APIs directly in code**.

This repository should be practical, code-first, and designed for engineers who already know software development but need a clear, demystified understanding of prompting on Amazon Bedrock.

Do **not** build the course around Bedrock console-native features such as Prompt management or Flows. Those are intentionally out of scope for this repo.

---

## 1) Audience and teaching goal

The target audience is **software engineers**.

The main teaching goal is to:
- demystify prompt engineering,
- show how Bedrock runtime inference evolved over time,
- explain why the **Converse API** was introduced after lower-level inference APIs,
- show how prompting matured from plain text prompting into more structured and reliable patterns,
- teach what matters for engineers who use the **Bedrock AWS client directly for inference**,
- focus on real examples and runnable exercises.

The learners should leave understanding not just how to write prompts, but how Bedrock evolved from:
1. raw model invocation,
2. to structured conversational requests,
3. to stronger output controls,
4. to tool use,
5. to performance optimizations like prompt caching,
6. to production-minded controls such as guardrails.

---

## 2) Critical scope constraints

These constraints are mandatory.

### In scope
Focus on Bedrock **runtime/API-based** usage in code, especially:
- `InvokeModel` and `InvokeModelWithResponseStream`
- `Converse` and `ConverseStream`
- prompt structure and prompt engineering fundamentals
- inference parameters
- structured outputs
- tool use / function calling patterns
- prompt caching
- optional advanced lesson on guardrails
- one capstone that combines multiple ideas

### Out of scope
Do **not** center or require:
- Prompt management
- Flows
- Bedrock console-heavy workflows
- no-code or low-code experiences

These may be briefly mentioned as out-of-scope Bedrock capabilities, but they should **not** be included as lessons.

---

## 3) Important Bedrock background you must preserve in the repo narrative

The repo must explain the historical and conceptual progression of Bedrock runtime prompting.

### Bedrock inference progression
Explain that Amazon Bedrock exposes multiple inference operations. The important runtime story for this course is:
- `InvokeModel` is the older, lower-level inference path with a **model-specific request body**.
- `InvokeModelWithResponseStream` is the streaming version of that low-level pattern.
- `Converse` was introduced later to provide a **unified request/response structure across supported models**.
- `ConverseStream` is the streaming variant of that newer unified interface.

The course should make clear that `Converse` helps standardize:
- messages,
- system prompts,
- multi-turn interactions,
- inference config,
- tool usage,
- and related features.

Make the narrative explicit: Bedrock evolved from model-specific invocation toward a more consistent application-facing abstraction.

### Structured outputs progression
Explain that teams often start with plain prompting such as “please return JSON,” but that this is fragile. Bedrock now supports **structured outputs** that conform to schemas and tool definitions, which is much more reliable for production use.

### Tool use progression
Explain that tool use is not “the model directly executes code.” Instead, the model can request or participate in tool usage, while the application remains in control of actual execution and the tool-result loop.

### Prompt caching progression
Explain that prompt caching is not a prompt technique for better reasoning. It is primarily a **latency and cost optimization** for repeated prompt prefixes or large repeated context.

### Guardrails framing
Explain that prompt engineering alone is not enough for production safety and policy control. Guardrails should be presented as a production-minded control layer, ideally as an optional advanced module.

---

## 4) Bedrock facts and expectations to reflect accurately

Use these points accurately in the repo content and code examples:

- Amazon Bedrock provides inference APIs including `InvokeModel`, `InvokeModelWithResponseStream`, `Converse`, and `ConverseStream`.
- `InvokeModel` uses a **model-specific** payload shape.
- `Converse` uses a more unified structure across supported models.
- `Converse` supports multi-turn conversations, system prompts, inference configuration, and related runtime features.
- Bedrock supports **structured outputs** for schema-conformant JSON responses.
- Bedrock supports **tool use**, where the application provides tool definitions and coordinates the execution/result loop.
- Bedrock supports **prompt caching** for supported models and scenarios with repeated prompt context.
- Bedrock supports **guardrails**, which can be shown as an advanced or optional lesson.

Where appropriate, design the repo to be implementation-friendly for current AWS SDK usage.

---

## 5) Desired repository philosophy

Build this as a **hands-on engineering course**, not a theory-only course.

Each lesson should feel like:
- a short concept explanation,
- one runnable example,
- one exercise,
- one expected outcome,
- one common mistake,
- one solution or reference solution.

The repo should be easy to clone and teach from in an internal workshop or self-paced format.

The tone should be:
- practical,
- direct,
- engineer-friendly,
- not hypey,
- not vague,
- not overly academic.

---

## 6) Required module set

Create the repo around this core module structure.

### Module 1 — InvokeModel vs Converse
Purpose:
- show the difference between the original low-level runtime interface and the newer unified conversational interface,
- explain why Converse came later,
- explain the advantages of Converse.

Required activity:
- a side-by-side example using both styles,
- learners should compare payload shapes and identify what became simpler with Converse.

### Module 2 — Prompt anatomy + prompt engineering basics
Purpose:
- explain that a prompt is more than a single string,
- teach system prompts, user messages, constraints, examples, delimiters, and output instructions,
- teach zero-shot vs few-shot thinking.

Required activity:
- learners improve a weak prompt into a better structured prompt.

### Module 3 — Inference parameters
Purpose:
- teach how runtime settings influence behavior,
- differentiate between prompt content and model decoding/config behavior.

Required activity:
- run the same task with multiple parameter settings,
- compare deterministic vs more open-ended behavior.

### Module 4 — Structured output
Purpose:
- show the progression from “please return JSON” to schema-constrained output,
- teach why structured outputs are operationally useful.

Required activity:
- compare naive JSON prompting versus structured output,
- validate the result against a schema.

### Module 5 — Tool use
Purpose:
- explain the full tool loop,
- show how application code remains in control,
- connect structured outputs to action-oriented workflows.

Required activity:
- implement a simple tool example,
- send tool results back into the model flow,
- produce a final grounded response.

### Module 6 — Prompt caching
Purpose:
- explain where prompt caching fits,
- show the difference between performance optimization and prompt design.

Required activity:
- identify stable repeated context,
- create a simple cached-prefix example,
- compare runs conceptually or empirically.

### Module 7 — Capstone
Purpose:
- combine several lessons into one small practical application.

Capstone must combine at least:
- Converse,
- good prompt structure,
- inference parameters,
- structured output,
- optionally tool use,
- optionally prompt caching.

### Optional Module 8 — Guardrails
Purpose:
- present production-oriented safety and policy controls,
- explain why prompt engineering is not enough.

Required activity:
- compare guarded and unguarded behavior using a simple example.

---

## 7) Which modules must include code

The repo should include runnable code for almost every module.

### Must include runnable code and an exercise
- Module 1 — InvokeModel vs Converse
- Module 2 — Prompt anatomy + prompt engineering basics
- Module 3 — Inference parameters
- Module 4 — Structured output
- Module 5 — Tool use
- Module 6 — Prompt caching
- Module 7 — Capstone

### Should probably include runnable code
- Optional Module 8 — Guardrails

### Can be mostly conceptual only in the README or intro material
- overall historical progression summary
- final recap / design patterns summary

---

## 8) Required repository structure

Create the repository with a clean structure like this or something very close to it:

```text
bedrock-prompting-course/
  README.md
  prerequisites/
    setup.md
    aws-auth.md
    model-access.md
  shared/
    python/
      bedrock_client.py
      converse_helpers.py
      pretty_print.py
      schemas.py
    js/
      bedrockClient.ts
  lessons/
    01-invoke-vs-converse/
    02-prompt-anatomy/
    03-inference-parameters/
    04-structured-output/
    05-tool-use/
    06-prompt-caching/
    07-capstone/
    08-guardrails-optional/
  datasets/
  solutions/
```

If you think a better variant is more effective, you may improve this structure, but preserve the same spirit.

---

## 9) Required lesson folder pattern

Every lesson folder should contain at least:
- `README.md`
- `concept.md`
- `exercise.md`
- `starter/`
- `solution/`
- `expected-output.md`

If useful, add:
- `test/`
- sample input files
- schema files
- helper utilities

Each lesson README should include:
- what the feature is,
- why AWS added it or why it matters,
- when to use it,
- one runnable snippet,
- one exercise,
- one common mistake.

---

## 10) Required deliverables from you

You must generate the full repo contents, not just a plan.

Deliver:

1. A polished top-level `README.md` for the course.
2. A recommended file/folder tree.
3. The contents of every lesson README.
4. The contents of every `concept.md` and `exercise.md`.
5. Starter code and solution code for each code-bearing lesson.
6. Shared helper utilities.
7. Setup instructions for Python and/or JavaScript.
8. Example `.env.example` or configuration guidance if needed.
9. A short instructor guide or facilitation guide.
10. A capstone specification and reference implementation.

The output should be complete enough that someone could paste the generated files into a GitHub repo and start refining or using it immediately.

---

## 11) Language and tooling preferences

Prefer **Python** as the primary teaching language.

You may optionally also include a lightweight JavaScript/TypeScript client example if it adds value, but Python should be the main path.

Assume the engineers are using:
- AWS credentials via normal AWS SDK configuration,
- direct Bedrock runtime API calls,
- likely Boto3 for Python.

Keep dependencies minimal.

Suggested minimal Python stack:
- `boto3`
- `pydantic` or `jsonschema` if helpful for structured output validation
- standard library where possible

---

## 12) Design requirements for code examples

Code examples must be:
- realistic,
- small enough to teach from,
- not overly magical,
- easy to run locally,
- clearly commented,
- separated into starter and solution when appropriate.

Prefer examples such as:
- text classification,
- extraction,
- support triage,
- order lookup,
- exchange rate lookup,
- small internal workflow style tasks,
- summary + extraction tasks.

Avoid toy examples that are too childish.

---

## 13) Pedagogical requirements

Teach engineers the distinctions between these ideas:

- prompt text vs request structure,
- request structure vs inference parameters,
- structured output vs naive JSON prompting,
- model output vs application-controlled tool execution,
- better prompting vs better runtime controls,
- better prompting vs cost/latency optimization,
- prompt engineering vs safety/guardrails.

Each lesson should reinforce one or more of these distinctions.

---

## 14) Explicit narrative to preserve

The course should consistently reinforce this progression narrative:

**plain prompt string → better prompt design → structured messages → controllable inference → reliable structured results → tool-mediated actions → latency/cost optimization → production safeguards**

This narrative is central. Build the repo around it.

---

## 15) What the final repo should feel like

The final repository should feel like an internal engineering education asset that is:
- credible,
- modern,
- practical,
- cleanly organized,
- suitable for workshop delivery or self-study,
- not dependent on Bedrock console features that the team does not use.

---

## 16) Quality bar

Be concrete and complete.

Do not stop at outlines.
Do not merely suggest modules.
Do not hand-wave implementation details.
Do not leave placeholders like “add example here later.”

Instead, produce actual repository-ready content.

If helpful, include:
- code comments,
- learning objectives,
- “why this matters” sections,
- “common pitfalls” callouts,
- short quizzes or reflection questions.

---

## 17) Reference grounding you should honor while generating the repo

As you generate the course materials, keep these official Amazon Bedrock realities in mind:
- Bedrock inference APIs include both low-level invocation and the newer Converse APIs.
- Converse provides a unified conversational structure across supported models.
- Structured outputs are for schema-conformant JSON and more reliable downstream integration.
- Tool use involves model/tool coordination, not direct uncontrolled code execution by the model.
- Prompt caching is primarily about improving performance and reducing repeated input cost where supported.
- Guardrails belong in the production-readiness/safety discussion.

You do not need to quote documentation verbatim, but your generated repository should reflect these realities accurately.

---

## 18) Final instruction

Now create the full GitHub repository contents for this course.

Return your output as a repository-ready deliverable with:
- a file tree,
- then each file’s contents in clearly labeled sections.

The result should be detailed enough that I can copy the files into a repo and have a strong first draft immediately.

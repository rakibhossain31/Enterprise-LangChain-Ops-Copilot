# System Card

## System name
Enterprise LangChain Ops Copilot

## Purpose
This system helps teams search internal knowledge, answer operational questions with citations, triage tickets, and monitor AI assistant behavior.

## Intended users
- Machine learning engineers
- Platform engineers
- SRE teams
- Security operations teams
- Technical support teams
- Portfolio reviewers and recruiters

## Inputs
- Markdown or text documents
- Operational tickets
- User questions
- Feedback ratings

## Outputs
- Citation-backed answers
- Retrieved evidence chunks
- Ticket category
- Severity and SLA risk
- Recommended next action
- Evaluation and monitoring reports

## Safety design
- Uses retrieved evidence instead of unsupported answers.
- Returns citations for important claims.
- Logs usage for auditing.
- Captures user feedback.
- Includes evaluation scripts.

## Limitations
- The default local generator is deterministic and simple.
- The TF-IDF retriever is suitable for demonstration, not enterprise-scale semantic search.
- No role-based access control is included.
- Human review is still required for operational decisions.

## Recommended production upgrades
- Add a secure vector database.
- Add role-based authorization.
- Add LangSmith tracing.
- Add OpenAI, Anthropic, Azure OpenAI, or local model provider.
- Add red-team tests and prompt injection tests.
- Add deployment to cloud infrastructure.

# Grid07 - Cognitive Routing & RAG System

## LangGraph Node Structure
The content engine uses 3 sequential nodes:
1. **decide_search** - Bot persona determines topic and search query
2. **web_search** - Executes mock_searxng_search tool for context
3. **draft_post** - Generates opinionated 280-char JSON post

## Prompt Injection Defense
Three-layer defense:
- **Pattern Detection**: Regex patterns catch "ignore instructions", "apologize", etc.
- **System Guardrails**: Immutable security rules in system prompt
- **Persona Preservation**: Bot rejects any persona-change attempts

The system successfully blocks injection attempts while maintaining original persona.
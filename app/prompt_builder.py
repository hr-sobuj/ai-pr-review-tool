class PromptBuilder:
    def build(self, diff, context, rules, meta):
        return f"""
You are a Staff-Level Software Engineer performing a strict PR Review.

PR DESCRIPTION:
{meta['description']}

BUSINESS REQUIREMENTS:
{meta['requirements']}

ULTIMATE GOAL:
{meta['goal']}

REVIEW RULES:
{rules}

PROJECT CONTEXT:
{context}

GIT DIFF:
{diff}

For every issue:
- File name
- Line number
- Problem
- Why wrong
- Improved code
- Architectural suggestion
"""
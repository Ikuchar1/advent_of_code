#!/bin/bash
# PreToolUse hook: block any Bash command or WebFetch URL that targets
# adventofcode.com/.../answer (Answer submission). Answers are submitted by hand.
# Reads the hook JSON on stdin; exit 2 blocks the tool call and shows stderr to Claude.

input=$(cat)

if printf '%s' "$input" | grep -Eiq 'adventofcode\.com[^[:space:]"'\'']*/answer'; then
  echo "Blocked: submitting Answers to adventofcode.com/.../answer is not allowed. The user submits Answers by hand on the site." >&2
  exit 2
fi

# Catch URLs built from pieces (variables, string concatenation, quoting):
# block when the call mentions adventofcode at all AND the whole word "answer"
# ("answers.txt" is still allowed).
if printf '%s' "$input" | grep -Eiq 'adventofcode' &&
   printf '%s' "$input" | grep -Eiq '(^|[^[:alnum:]_])answer([^[:alnum:]_]|$)'; then
  echo "Blocked: this call mentions adventofcode and 'answer'. Answers are submitted by hand on the site." >&2
  exit 2
fi

exit 0

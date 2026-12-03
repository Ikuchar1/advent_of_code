# Puzzle text, Inputs and Examples live in a private submodule

AoC's creator asks that Puzzle text and Inputs not be published, but this repo is public and the owner still wants to read those files on GitHub later. So they live in a separate private repo, mounted here as a git submodule, rather than next to each day's Solution. Answers stay in the public repo, beside the code, as a per-day file.

## Considered Options

- **git-crypt in this repo**: keeps files beside the code, but GitHub shows them as encrypted bytes, so they can't be read on the website.
- **Gitignored, local only**: simplest, but nothing is viewable on GitHub and there is no off-machine backup.

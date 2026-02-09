# Blog Post Refresh Agent

This project is a simple content refresh system that analyzes an existing blog post and produces a refreshed version with improved structure and clarity while respecting editorial boundaries.

## What the System Does

- Parses an existing blog post written in Markdown
- Evaluates outbound links for basic reliability signals
- Plans structural changes to ensure no more than 6 main sections
- Requires explicit approval before modifying any section
- Applies only approved changes and preserves rejected sections verbatim

## How to Run

This project was intentionally kept minimal to focus on decision-making and safety boundaries rather than UI polish.

```bash
python main.py

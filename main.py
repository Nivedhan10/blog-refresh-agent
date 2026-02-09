from agent.parser import parse_blog
from agent.link_checker import evaluate_links
from agent.planner import plan_changes
from agent.approver import approve
from agent.editor import apply_edits

with open("input/original_blog.md") as f:
    content = f.read()

sections = parse_blog(content)
plan = plan_changes(sections)
approvals = approve(plan)
final_sections = apply_edits(sections, plan, approvals)

with open("output/refreshed_blog.md", "w") as f:
    for sec in final_sections:
        f.write(f"## {sec['title']}\n{sec['body']}\n\n")

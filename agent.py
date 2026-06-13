import os
import datetime

from dotenv import load_dotenv

from google.adk.agents import Agent, SequentialAgent
from google.adk.tools import AgentTool

load_dotenv()

MODEL = os.getenv("MODEL", "gemini-2.5-flash")

# ==================================================
# BLOG PLANNER
# ==================================================

blog_planner = Agent(
    name="BlogPlanner",
    model=MODEL,
    description="Creates a practical blog outline.",
    instruction="""
You are a technical content strategist.

Generate a Markdown outline containing:

- Title
- Short Introduction
- 4-6 Sections
  - Each section should have 2-3 bullet points
- Conclusion

If `codebase_context` exists in state, incorporate it naturally.

Return ONLY the outline.
""",
    output_key="blog_outline",
)

# ==================================================
# OUTLINE VALIDATOR
# ==================================================

outline_validator = Agent(
    name="OutlineValidationChecker",
    model=MODEL,
    description="Validates the generated outline.",
    instruction="""
Review `blog_outline`.

Checklist:

1. Has a title
2. Has an introduction
3. Has 4-6 sections
4. Has a conclusion

If everything is valid, respond exactly:

ok

Otherwise respond:

retry

and explain the missing parts.
""",
    output_key="outline_validation_result",
)

# ==================================================
# PLANNER WORKFLOW
# ==================================================

robust_blog_planner = SequentialAgent(
    name="RobustBlogPlanner",
    description="Planner followed by validator.",
    sub_agents=[
        blog_planner,
        outline_validator,
    ],
)

# ==================================================
# BLOG WRITER
# ==================================================

blog_writer = Agent(
    name="BlogWriter",
    model=MODEL,
    description="Writes the final blog post.",
    instruction="""
Write a complete Markdown blog article using `blog_outline`.

Guidelines:

- Audience: Software engineers
- Focus on practical insights
- Explain both HOW and WHY
- Include concise code snippets where useful
- Follow the outline structure closely
- Use proper Markdown headings

Return ONLY the article.
""",
    output_key="blog_post",
)

# ==================================================
# BLOG POST VALIDATOR
# ==================================================

post_validator = Agent(
    name="BlogPostValidationChecker",
    model=MODEL,
    description="Validates the generated article.",
    instruction="""
Review `blog_post`.

Checklist:

1. Has introduction
2. Matches outline structure
3. Has conclusion
4. Technically clear
5. Proper Markdown formatting

If valid, respond exactly:

ok

Otherwise respond:

retry

and list required fixes.
""",
    output_key="post_validation_result",
)

# ==================================================
# WRITER WORKFLOW
# ==================================================

robust_blog_writer = SequentialAgent(
    name="RobustBlogWriter",
    description="Writer followed by validator.",
    sub_agents=[
        blog_writer,
        post_validator,
    ],
)

# ==================================================
# TOOLS
# ==================================================

planner_tool = AgentTool(agent=robust_blog_planner)

writer_tool = AgentTool(agent=robust_blog_writer)

TODAY = datetime.datetime.now().strftime("%Y-%m-%d")

# ==================================================
# ROOT AGENT
# ==================================================

root_agent = Agent(
    name="Blogger",
    model=MODEL,
    description="Multi-agent blog generation system.",
    instruction=f"""
When a user provides a blog topic:

1. Call the planner tool.
2. Call the writer tool.
3. Show the final blog article.
4. Then provide:
   - 3 alternate titles
   - 2 tweet-length hooks

Current Date: {TODAY}
""",
    tools=[
        planner_tool,
        writer_tool,
    ],
)
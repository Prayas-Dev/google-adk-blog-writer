# AI Multi-Agent Blog Writer using Google ADK

A multi-agent blog generation system built with the Google Agent Development Kit (ADK) and Gemini models.

The project demonstrates how multiple AI agents can collaborate to plan, validate, and write high-quality technical blog posts using an agentic workflow.

---

## Overview

This project implements a structured content generation pipeline where specialized AI agents perform different tasks:

1. Blog Planning
2. Outline Validation
3. Blog Writing
4. Blog Validation

The agents are orchestrated using Google ADK's workflow capabilities and AgentTool integration.

---

## Features

* Multi-agent architecture
* Technical blog generation
* Automated outline creation
* Outline quality validation
* Full article generation
* Blog quality validation
* Agent-as-a-Tool pattern
* Google Gemini integration
* Google ADK workflow orchestration
* Markdown output

---

## Architecture

![Architecture](screenshots/architecture.png)

### Workflow

1. User provides a topic
2. Root Agent invokes Planner Tool
3. Planner Agent generates outline
4. Validator checks outline
5. Root Agent invokes Writer Tool
6. Writer Agent generates article
7. Validator checks article
8. Final blog is returned

### Agents

#### Blog Planner

Responsible for creating a structured blog outline.

Output includes:

* Title
* Introduction
* 4–6 Sections
* Conclusion

---

#### Outline Validation Agent

Validates that the generated outline contains:

* Title
* Introduction
* 4–6 Sections
* Conclusion

---

#### Blog Writer

Generates a complete technical blog post from the approved outline.

Focuses on:

* Practical insights
* Technical depth
* Real-world examples
* Markdown formatting

---

#### Blog Validation Agent

Checks the generated article for:

* Structural consistency
* Technical clarity
* Proper conclusion
* Readability

---

## Output

![Output](screenshots/ui.png)

---

## Tech Stack

* Python 3.12+
* Google ADK 2.2.0
* Gemini Models
* python-dotenv

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/ai-multi-agent-blogger.git

cd ai-multi-agent-blogger
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/macOS

```bash
python -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install google-adk python-dotenv
```

---

## API Key Setup

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_API_KEY_HERE
```

Never commit your API key to GitHub.

---

## Running the Project

### Start ADK Web UI

```bash
adk web
```

Open:

```text
http://localhost:8000
```

or the URL shown in the terminal.

---

## Example Prompt

```text
Write a technical blog about Retrieval-Augmented Generation (RAG) for production AI systems.
```

---

## Sample Workflow

```text
User Input
    ↓
Planner Agent
    ↓
Outline Validation
    ↓
Writer Agent
    ↓
Post Validation
    ↓
Final Blog
```

---

## Project Structure

```text
project/
│
├── blogger.py
├── README.md
├── requirements.txt
├── .env
├── .gitignore
└── screenshots/
```

---

## Learning Outcomes

This project demonstrates:

* Agentic AI systems
* Workflow orchestration
* Multi-agent collaboration
* Prompt engineering
* Validation-driven generation
* Google ADK fundamentals
* Gemini model integration

---

## Future Improvements

* Automatic retry loops using LoopAgent
* Web research agent
* SEO optimization agent
* Fact-checking agent
* Citation generation
* Trend analysis agent
* Image generation support
* Blog publishing integrations
* Medium/Dev.to export support

---

## License

MIT License

Feel free to use, modify, and extend this project.

---

## Author

Prayas Pandey

Computer Engineering Student

Interested in:

* AI Agents
* LLM Systems
* Open Source
* Distributed Systems
* Full Stack Development

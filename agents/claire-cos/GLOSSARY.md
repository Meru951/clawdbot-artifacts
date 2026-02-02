# Technical Glossary for Meru

*Plain English explanations of technical terms used in Editrix work.*

---

## A

### Agent
A separate AI "worker" with its own memory and personality. Claire, Mary, Diana, and the CTO are all agents. Each has their own workspace and can work independently.

### Annotation
A mark added to a PDF — highlights, sticky notes, strikethroughs. When Mary "annotates" a PDF, she's adding marks to show corrections.

### API (Application Programming Interface)
A way for software to talk to other software. When Mary uses the "Google API" she's sending requests to Google's servers and getting responses back. Think of it like a restaurant menu — you order (request), the kitchen makes it (processing), and you get your food (response).

### API Key
A password that lets software access an API. Like a membership card that proves you're allowed to use the service.

---

## B

### Bbox / Bounding Box
The rectangular coordinates that define where something is on a page. Four numbers: left edge, top edge, right edge, bottom edge. Used to place highlights precisely on PDF text.

### Boolean
A value that's either True or False. Like a light switch — on or off, nothing in between.

### Branch (Git)
A separate version of code that can be worked on without affecting the main version. Like making a photocopy to experiment on before changing the original.

---

## C

### Cache
A storage area that keeps copies of things you've already computed, so you don't have to redo the work. Like keeping leftover dinner in the fridge instead of cooking again.

### CLI (Command Line Interface)
A text-based way to control software by typing commands. The black window with text that programmers use. Opposite of clicking buttons in a graphical interface.

### Commit (Git)
A saved snapshot of code changes. Like pressing "save" but with a description of what changed. Each commit has a unique ID (like `69fb185`).

### Cron / Cron Job
A scheduled task that runs automatically at set times. Named after the Greek word for time (chronos). When I say "Diana has a cron job at 9am," I mean she's set to wake up automatically at 9am.

**Cron expressions** look like `0 9 * * *` which means "at minute 0, hour 9, every day, every month, every weekday" = 9:00 AM daily.

### CSS (Cascading Style Sheets)
The code that controls how things look on a webpage — colors, fonts, spacing, layout. HTML is the content, CSS is the styling.

---

## D

### Dashboard
A visual display showing status and information at a glance. Like a car dashboard shows speed and fuel, our dashboard shows proofreading progress.

### Dependencies
Other software that your software needs to run. If Mary's code needs PyMuPDF to work, PyMuPDF is a "dependency."

### Deploy
To put software somewhere it can actually be used. Like moving from rehearsal to the live stage.

---

## E

### Endpoint
A specific URL where an API accepts requests. Like different departments in a company — you call different numbers for sales vs support.

### Environment Variable (env var)
A setting stored on the computer that software can read. Like a sticky note on your desk that programs can look at. `GOOGLE_API_KEY` is an env var that stores our Google password.

### Extraction
Pulling text and data out of a PDF. The PDF is an image-like format; extraction reads the actual words.

---

## F

### False Positive
When the system flags something as wrong when it's actually correct. Like a smoke alarm going off when you're just cooking — it detected "smoke" but there's no fire.

### Framework
A pre-built structure that makes building software easier. Like a house frame — you don't build from scratch, you fill in the walls.

### Function
A reusable piece of code that does one specific thing. Like a recipe — give it ingredients (inputs), it produces a dish (output).

---

## G

### Git
Version control software that tracks changes to code. Like "track changes" in Word, but much more powerful. Lets multiple people work on code without overwriting each other.

### GitHub
A website that stores Git projects online. Like Google Drive but for code. Our proofreader code lives at github.com/Meru951/pdf-markup-proofreader.

---

## H

### Heartbeat
A regular check-in signal. When Diana "wakes on heartbeat," she receives a scheduled ping that says "are you there? anything to do?" This keeps agents active without running constantly.

### HTML (HyperText Markup Language)
The code that defines the content and structure of a webpage. The skeleton that CSS dresses up.

### HTTP/HTTPS
The protocol (set of rules) for sending data over the web. HTTPS is the secure version. When you visit a website, your browser uses HTTP to request the page.

---

## I

### IDE (Integrated Development Environment)
Software for writing code, with helpful features like autocomplete and error highlighting. Like Microsoft Word but for programmers.

### Index (in databases/search)
An organized lookup table that makes searching faster. Like the index at the back of a book — instead of reading every page, you look up the topic directly.

### Iteration
One cycle through a process. "The next iteration" means the next round of improvements.

---

## J

### JavaScript (JS)
The programming language that makes websites interactive. When a button does something when you click it, that's usually JavaScript.

### JSON (JavaScript Object Notation)
A format for storing structured data in plain text. Looks like:
```json
{"name": "Meru", "role": "CEO"}
```
Human-readable but also machine-readable.

### JSONL (JSON Lines)
JSON but with one object per line. Good for logs and data streams.

---

## L

### Lemma
The base form of a word. "Running," "ran," and "runs" all have the lemma "run." "Extinguishes" has the lemma "extinguish." Used in text analysis to group word variations.

### Library
Pre-written code you can use in your own project. Like buying pre-made pasta sauce instead of making it from tomatoes.

### LLM (Large Language Model)
The AI technology behind ChatGPT, Claude, etc. "Large" because it has billions of parameters. "Language Model" because it predicts and generates text.

### Localhost
Your own computer when running a web server. `http://localhost:5000` means "the website running on my machine, port 5000."

### Log
A record of what happened. Like a diary that software keeps automatically. "Check the logs" means look at what the system recorded.

---

## M

### Markdown
A simple way to format text using symbols. `**bold**` becomes **bold**, `# Heading` becomes a heading. This glossary is written in Markdown.

### Merge (Git)
Combining changes from one branch into another. Like incorporating edits from a colleague's copy back into your master document.

### Module
A file containing code that can be imported into other code. Like a chapter in a book — self-contained but part of the whole.

---

## N

### Node
In our system, a device (phone, computer) connected to Clawdbot. Also: Node.js is a platform for running JavaScript outside browsers.

### Normalize
To standardize data into a consistent format. "Normalizing whitespace" means turning multiple spaces, tabs, and newlines into single spaces.

---

## O

### OCR (Optical Character Recognition)
Technology that reads text from images. How your phone converts a photo of a document into editable text.

### Orphan (Typography)
The first line of a paragraph sitting alone at the bottom of a page. Considered ugly in typesetting.

### Output
What comes out of a process. The proofed PDF is the "output" of the proofreading pipeline.

---

## P

### Parameter
A value you pass into a function to customize what it does. Like ingredients in a recipe — different parameters, different results.

### Parse
To read and interpret structured data. "Parsing the JSON" means reading the JSON file and understanding its contents.

### Pipeline
A sequence of processing steps where each step's output becomes the next step's input. Our proofreading pipeline: Extract → Proofread → Annotate → Output.

### Port
A numbered channel on a computer for network connections. `localhost:5000` means "my computer, channel 5000." Different programs use different ports.

### PR (Pull Request)
A request to merge code changes on GitHub. "Open a PR" means "submit these changes for review."

### Push (Git)
Upload your commits to GitHub. Opposite of "pull" (download).

### PyMuPDF / fitz
A Python library for reading and editing PDFs. "fitz" is its nickname. Mary uses this to add highlights to proofs.

### Python
A popular programming language known for being readable. Most of our tools are written in Python.

---

## Q

### Query
A request for information, OR a question for the editor. In Mary's output, "queries" are suggestions that need human judgment (vs "corrections" which are clear fixes).

---

## R

### Recall (in evaluation)
The percentage of actual errors that were caught. If there were 100 errors and Mary found 70, her recall is 70%. Compare to "precision."

### Regex (Regular Expression)
A pattern for matching text. Like a smart search that can find "any word ending in -ing" or "any phone number format."

### Repo / Repository
A project folder tracked by Git. "The repo" usually means the main code folder on GitHub.

### REST API
A common style of API that uses web URLs. "RESTful" means following this pattern.

### Running Head
The text that appears at the top of each page in a book (often the chapter title or author name).

---

## S

### Schema
The structure/shape that data should follow. Like a form with specific fields — the schema says what fields exist and what type each should be.

### Script
A small program that automates a task. "Run the script" means execute this automation.

### SDK (Software Development Kit)
A package of tools for building software for a specific platform. Like a Lego set with instructions.

### Server
A computer that provides services to other computers. When Mary runs a "UI server," your browser connects to it to see the dashboard.

### Session
A continuous interaction with an agent. Each conversation is a session with its own memory and context.

### Spawn
To create a new process or agent. "Spawn a sub-agent" means start a new AI worker for a specific task.

### SQL (Structured Query Language)
Language for talking to databases. "SELECT * FROM books" means "get all books."

### String
Text data in programming. "Hello world" is a string.

---

## T

### Template
A pre-made structure with blanks to fill in. The handover "template mode" uses fixed phrases with variables swapped in.

### Terminal
The application where you type commands (CLI). On Mac, it's literally called "Terminal."

### Token
A unit of text for AI models (roughly a word or part of a word). Also: an authentication key.

### Transitive Verb
A verb that needs a direct object. "She threw [the ball]" — threw is transitive. "She slept" — slept is intransitive (no object needed).

---

## U

### UI (User Interface)
What users see and interact with. Buttons, screens, displays. The dashboard is Mary's UI.

### Unanchored
In our proofs: a correction that couldn't be placed precisely on the PDF text. It floats in the margin without a highlight showing exactly where.

### URL (Uniform Resource Locator)
A web address. `https://editrix.ai` is a URL.

---

## V

### Validation
Checking that data meets requirements. "Validate the JSON" means check it's properly formatted.

### Variable
A named container for data. Like a labeled box — `page_count = 374` means the box labeled "page_count" contains 374.

### Version Control
System for tracking changes over time. Git is version control. Lets you see history, undo mistakes, collaborate safely.

---

## W

### WebSocket
A way for browsers to maintain an ongoing connection with a server. Unlike regular HTTP (request → response → done), WebSocket stays open for continuous communication.

### Widget
A small UI component. The chat widget is the little chat box on a webpage.

### Widow (Typography)
The last line of a paragraph sitting alone at the top of a page. Considered ugly in typesetting.

### Workspace
A folder containing an agent's files and memory. Claire's workspace is `/Users/clawdbotsandbox/clawd/`.

---

## Numbers & Symbols

### 200, 404, 500 (HTTP Status Codes)
- **200** = Success, everything worked
- **404** = Not found (the famous "page not found")
- **500** = Server error (something broke)

### `/` (Path)
In file paths, `/` separates folders. `/Users/clawdbotsandbox/clawd/` means: start at root → Users folder → clawdbotsandbox folder → clawd folder.

### `~` (Tilde)
Shorthand for your home folder. `~/Desktop` means `/Users/[your-username]/Desktop`.

---

## Editrix-Specific Terms

### Claire
Your Chief of Staff AI agent (that's me). Coordinates between you and other agents.

### Mary (PDF-CTO)
The AI agent responsible for PDF proofreading. Her workspace is `/clawd-cto-pdf/`.

### Diana
The AI agent responsible for editor training curriculum. Her workspace is `/clawd-diana/`.

### The CTO
The AI agent for technical architecture. Workspace is `/clawd-cto/`.

### Handover / "The Netflix"
The cinematic presentation that walks an editor through a manuscript before they proofread. Named "Netflix" because it plays like a movie.

### Proofreader V3
Mary's core proofreading engine that analyzes text and finds errors.

### Editorial Considerations
Items Mary flagged but didn't auto-correct — they need human judgment.

### Style Fingerprint
Mary's analysis of a manuscript's conventions: British/American spelling, dash style, etc.

### Book Map
Mary's structural analysis: where chapters start, prelims, back matter.

---

*Last updated: 1 Feb 2026*

*Add new terms as they come up. This is a living document.*

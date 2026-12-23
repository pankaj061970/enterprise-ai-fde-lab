# Week 1: Python OOP & Error Handling Revision Notes

## Part 1: Object-Oriented Programming (`alert_router.py`)

### 1. `@dataclass` (Clean Data Models)
- **Mental Model:** Like `[PSCustomObject]` in PowerShell—bundles fields (`sender`, `subject`, `risk_score`) into one clean packet.
- **When to use:** Whenever a class mostly holds data rather than heavy logic.
- **Key Syntax:**
  ```python
  @dataclass
  class EmailAlert:
      sender: str
      subject: str
      risk_score: int
  ```

### 2. `ABC` & `@abstractmethod` (Strict Compliance Rules)
- **Mental Model:** Security compliance checklist—forces every connector to build required methods before running.
- **When to use:** Building plug-and-play client integrations (Proofpoint, Defender, ServiceNow).
- **Key Syntax:**
  ```python
  class AlertAction(ABC):
      @abstractmethod
      def execute(self, alert: EmailAlert):
          pass
  ```

### 3. Polymorphism (Same Button Name, Different Action)
- **Mental Model:** Both `QuarantineAction` and `LogOnlyAction` use `.execute(alert)`, so the engine triggers either one the exact same way.
- **When to use:** Swapping between different client tools without changing your main routing logic.

### 4. Composition ("Has-A" Architecture)
- **Mental Model:** Your Splendor bike *has an* engine and headlight—plug tools into `__init__` instead of using Inheritance.
- **When to use:** Building routers and AI Agents (LangChain tools) so tools can be upgraded easily.
- **Key Syntax:**
  ```python
  class SecurityEngine:
      def __init__(self, high_risk_tool: AlertAction, low_risk_tool: AlertAction):
          self.high_risk_tool = high_risk_tool
          self.low_risk_tool = low_risk_tool
  ```

## Part 2: Error Handling (`log_parser.py`)

### 1. `try / except / else / finally`
- **Mental Model:** Like `Try / Catch / Finally` in PowerShell—quarantines one corrupted log line so the rest of the batch keeps running.
- **When to use:** Parsing messy client logs, CSVs, or external API responses where bad data is guaranteed.
- **Key Syntax:**
  - `try:` risky code (`int(parts[2])`)
  - `except ValueError:` catch specific error only
  - `else:` runs only if zero errors occurred
  - `finally:` always runs at the end (cleanup/counters)


## Part 3: File Streaming & Generators (`log_streamer.py`)

### 1. Context Managers (`with open(...)`)
- **Mental Model:** Automatic door closer—opens a log file safely and guarantees it closes even if an error crashes the loop.
- **When to use:** Every time you read or write a file (`.log`, `.csv`, `.json`).
- **Key Syntax:**
  ```python
  with open(filepath, "r") as data:
      for line in data:
          clean = line.strip()
  ```

### 2. Generators (`yield` vs. `return`)
- **Mental Model:** Water tap (`yield`) vs. water tank (`return`). `yield` pauses the function and hands back **1 clean alert at a time** instead of loading a 50GB log file into RAM.
- **When to use:** Parsing massive enterprise log exports, streaming API pages, or feeding LLM pipelines without memory crashes.
- **Key Syntax:**
  ```python
  def stream_valid_alerts(filepath):
      with open(filepath, "r") as data:
          for line in data:
              # ... try/except parsing ...
              yield (sender, subject, risk_score)
  ```

### 3. FDE Interview Talking Point (Week 1)
- *"Never use `.readlines()` on production logs—combine `with open()` and a `yield` generator inside a `try/except (ValueError, IndexError)` block so a 50GB log file uses <15MB of RAM and skips corrupted rows without crashing."*


# Week 2: JSON, REST APIs & OAuth 2.0 Revision Notes

## Part 1: Enterprise JSON Parsing (`json_parser.py`)

### 1. What JSON Actually Is
- **Mental Model:** Just **key-value objects (`{ ... }`)** and **arrays (`[ ... ]`)** nested inside one another—almost identical to Python dictionaries and lists.
- **Navigating Nested JSON:**
  - Curly braces `{ ... }` -> unlock by **key name**: `data["messagesBlocked"]` or `msg["sender"]`
  - Square brackets `[ ... ]` -> **loop over items**: `for msg in data["messagesBlocked"]:`

### 2. `json.load()` vs. `json.loads()`
- **Mental Model:** `json.load(file)` reads JSON from a **file** on disk; `json.loads(text)` parses a raw JSON **string** (like an API payload).
- **Key Syntax:**
  ```python
  with open(r"C:\Users\panka\FDE\W2\tap_events.json", "r") as file:
      data = json.load(file)
  ```

### 3. Defensive Lookups with `.get(key, default)`
- **Mental Model:** Safety shield against missing fields in messy enterprise API responses—prevents `KeyError` and `NoneType` comparison crashes.
- **Key Syntax:**
  ```python
  score = msg.get("phishScore", 0)  # Returns 0 if "phishScore" is missing
  ```


## Part 2: Live REST APIs & HTTP Errors (`api_client.py`)

### 1. Anatomy of a REST API URL
- **Mental Model:** Office building (`host`) + specific room (`path`).
- **Key Syntax:**
  ```python
  host = "://github.com"       # Server / Building
  path = "/users/octocat"       # Endpoint / Room
  url = "https://" + host + path
  ```

### 2. Making Safe `GET` Requests (`requests`)
- **Production Rules:**
  1. Always pass `timeout=5` so a hung server never freezes your app.
  2. Always call `response.raise_for_status()` so `4xx`/`5xx` responses trigger `HTTPError` instead of silently returning HTML error pages.
  3. Extract JSON with `response.json()` (always include parentheses `()`).

### 3. Enterprise HTTP Status Codes (`requests.exceptions.HTTPError`)
- **`200 OK`:** Request succeeded.
- **`401 Unauthorized`:** Expired or invalid Bearer / Azure AD token -> refresh token.
- **`403 Forbidden`:** Valid token, but missing API permissions in Entra ID.
- **`404 Not Found`:** Wrong URL `path` or missing record ID.
- **`429 Too Many Requests`:** API rate limit hit -> pause (`time.sleep()`) and retry.
- **`500 / 503 Server Error`:** Remote vendor server crashed temporarily.
- **Inspecting the Status Code:**
  ```python
  except requests.exceptions.HTTPError as err:
      status = err.response.status_code
      print(f"[HTTP ERROR {status}] {err}")
  ```

## Part 3: OAuth 2.0 Bearer Tokens, HTTP Headers & `.env` Secrets (`secure_api_client.py`)

### 1. Protecting Secrets (`.env` + `python-dotenv` + `.gitignore`)
- **Rule #1 of Enterprise Security:** Never hardcode API keys, Bearer tokens, or Azure AD Client Secrets inside `.py` files.
- **3-Part Security Lock:**
  1. **`.env` (Local Vault):** Stores `KEY=VALUE` pairs on disk (`AZURE_BEARER_TOKEN=...`).
  2. **`.gitignore`:** Lists `.env` so Git never pushes your secrets to GitHub.
  3. **`load_dotenv()` + `os.getenv("KEY")`:** Loads `.env` into RAM at runtime without exposing raw strings in code.

### 2. Anatomy of an HTTP Request & `headers`
- **Mental Model:** Entering a high-security office building:
  - `url` = Building address & room (`https://httpbin.org`)
  - `requests.get(...)` = Requesting read-only access
  - `headers` = Security badge scanned at the turnstile (sent as metadata before the body)
  - `timeout=5` = Max seconds to wait before walking away (`Timeout` error)
- **Why `headers = {"Authorization": f"Bearer {token}"}`:**
  - `"Authorization"` is the global HTTP standard header for credentials.
  - `"Bearer"` means *"Whoever is carrying this verified OAuth token is authorized to enter."*
  - **Mandatory Space:** Always put a space between `Bearer` and `{token}` (`f"Bearer {token}"`), otherwise the server cannot parse the token and rejects with `401 Unauthorized`.

### 3. End-to-End Execution Timeline (Start to Finish)
1. **Disk -> RAM:** `load_dotenv()` reads `.env`; `os.getenv()` stores the secret in `token`.
2. **Envelope Creation:** `headers` packs `{"Authorization": f"Bearer {token}"}`.
3. **HTTPS Transmission:** `requests.get(url, headers=headers, timeout=5)` opens an encrypted TLS tunnel and sends the HTTP `GET` packet with your `Authorization` header.
4. **Server Verification:** Server validates the `Bearer` token and returns `200 OK` + JSON (or `401 Unauthorized` if invalid/missing).
5. **Status Gatekeeper:** `response.raise_for_status()` immediately raises `HTTPError` on `4xx`/`5xx` responses so bad responses never crash `response.json()`.
6. **JSON Extraction:** `response.json()` converts the reply into a Python dictionary.

### 4. FDE Interview Talking Point (Week 2)
- *"When integrating enterprise APIs like Microsoft Graph or Proofpoint TAP, I store OAuth credentials in `.env` (excluded via `.gitignore`), pass `Authorization: Bearer <token>` in HTTP headers, enforce `timeout=5`, and call `response.raise_for_status()` to catch `401` token expirations and `429` rate limits cleanly."*



------------

# Week 3: Virtual Environments, Dependencies & GitHub Revision Notes

## Part 1: Virtual Environments (`venv`) & `requirements.txt`

### 1. What `venv` Is & Why FDEs Use It
- **Mental Model:** An isolated Python bubble (`C:\Users\panka\FDE\venv\`) built strictly for one project so installing AI libraries (`openai`, `langchain`, `chromadb`) never breaks your global Windows Python or conflicts with other client projects.
- **How to Create & Activate on Windows PowerShell:**
  1. Create once per project: `python -m venv venv`
  2. Allow local PowerShell scripts once: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
  3. Activate every time you open your project: `.\venv\Scripts\Activate.ps1`
  - *Visual check:* You know it is active when green **`(venv)`** appears at the start of your prompt (`(venv) PS C:\Users\panka\FDE>`).

### 2. Managing Reproducible Dependencies (`requirements.txt`)
- **Mental Model:** A shopping list of every exact library and version (`requests==2.32.3`, `python-dotenv==1.0.1`) your project needs so another engineer or client server can recreate your environment identically.
- **Key Commands:**
  - Install packages inside active `(venv)`: `pip install requests python-dotenv`
  - Export exact versions to file: `pip freeze > requirements.txt`
  - Inspect file in PowerShell: `cat requirements.txt`
  - Recreate environment on any new machine/server: `pip install -r requirements.txt`

### 3. FDE Interview Talking Point (Week 3, Part 1)
- *"Never install project dependencies globally—always isolate client automation projects inside a `venv` and pin exact versions with `pip freeze > requirements.txt` so deployments across dev, staging, and client servers are 100% reproducible."*

## Part 2: Git, `.gitignore` & GitHub Portfolio Workflow

### 1. The 3-Zone Mental Model of Git (Why Commands Work the Way They Do)
Every Git repository on your laptop has **3 distinct zones** that code passes through before reaching GitHub:
1. **Working Directory (`C:\Users\panka\FDE\`):** Your live folder in VS Code where you edit `.py` files.
2. **Staging Area (`git add .`):** A "shipping box" where you pack only the clean files you want to include in your next snapshot.
3. **Local Repository (`git commit -m "..."`):** Your permanent local history vault (`.git/` folder) saving that exact snapshot on your laptop.
4. **Remote Repository (`git push`):** Your cloud backup & public portfolio on GitHub (`https://github.com`).

### 2. Security Gatekeeper (`.gitignore`)
- **Purpose:** Tells Git which files and folders must **never** be packed into the staging box (`git add .`), even if they sit inside your project directory.
- **Mandatory 4-Line Python `.gitignore`:**
  ```gitignore
  venv/          # Excludes 10,000+ installed library files (recreated via requirements.txt)
  .env           # Excludes API keys, Bearer tokens, and Azure AD Client Secrets
  __pycache__/   # Excludes temporary compiled bytecode folders
  *.pyc          # Excludes individual compiled Python cache files
  ```
- **Golden Rule:** Always create `.gitignore` **before** your very first `git add .`—once a secret `.env` file is committed to Git history, simply deleting it later does not erase it from past commits.

### 3. Essential Git Commands (First-Time Setup vs. Daily Workflow)

#### A. One-Time Setup on a New Laptop
- `winget install --id Git.Git -e --source winget` -> Install Git + Git Bash on Windows.
- `git config --global user.name "Pankaj Mali"` -> Attach your name to every commit.
- `git config --global user.email "your-github-email@example.com"` -> Link commits to your GitHub profile graph.
- `git init` -> Initialize a hidden `.git` history database in your project root.
- `git branch -M main` -> Rename default branch to `main`.
- `git remote add origin <repo-url>` -> Connect your local repo to your remote GitHub URL.

#### B. Daily Workflow (Every Time You Finish a Coding Brick)
1. `git status` -> Check which files were modified or created (and verify `.env` / `venv/` are hidden).
2. `git add .` -> Move all clean changes into the Staging Area.
3. `git commit -m "feat: clear description of what you built"` -> Save a permanent snapshot locally.
4. `git push` -> Upload your new commits to GitHub (use `git push -u origin main` only on the very first push).

### 4. FDE Interview Talking Point (Week 3, Part 2)
- *"Before pushing any enterprise automation or AI integration to GitHub, I configure `.gitignore` to strictly exclude `.env` credentials and `venv/` binaries, pin dependencies in `requirements.txt`, and use atomic, descriptive commits (`feat:`, `fix:`) so client deployments are auditable, secure, and reproducible."*


### API Triage Pipeline Basics (Python)
* **`response.raise_for_status()`**: Checks the HTTP status code of an API response and automatically raises an `HTTPError` if it failed (4xx or 5xx).
* **`response.json()`**: Parses incoming raw JSON text into a native Python `dict` or `list` so it can be indexed or looped through.
* **`for item in raw_events[:5]:`**: Uses list slicing (`[:5]`) to grab only the first 5 elements (indices 0–4) as a safe preview batch before processing the full dataset.


### 5. Environment Security & Dependency Management (Week 3, Part 3)
* **`.env` & `os.getenv()`**: Store sensitive secrets (like `AZURE_BEARER_TOKEN` or API keys) in a local `.env` file loaded via `python-dotenv`, never hardcoded in scripts.
* **`.gitignore`**: Always add `.env` and `venv/` before running `git add .` to prevent credential leaks and bloated repository commits.
* **`requirements.txt`**: Run `pip freeze > requirements.txt` to lock exact package versions so clients or teammates can recreate the environment with `pip install -r requirements.txt`.

### 6. Enterprise API Authentication & Parsing (Week 4, Part 1)
* **Bearer Token Headers**: Pass authentication tokens in HTTP headers (`headers = {"Authorization": f"Bearer {token}"}`) when calling Microsoft Graph, Proofpoint, or Azure App Service endpoints.
* **Client Credentials Flow (OAuth 2.0)**: Machine-to-machine authentication where a Python script exchanges a `client_id` and `client_secret` for a short-lived JWT access token without user interaction.
* **Safe Dictionary Extraction**: Use `item.get("key", "default")` instead of `item["key"]` inside loops so missing API fields do not crash automated pipelines with a `KeyError`.

### 7. Asynchronous Concurrency with `asyncio` (Week 4, Part 2)
* **Why `asyncio` for FDEs**: Standard `requests` blocks execution while waiting for one API call to finish; `asyncio` + `httpx.AsyncClient()` lets a single script fetch or triage dozens of slow enterprise API endpoints concurrently.
* **Core Keywords**:
  * `async def` -> Defines a non-blocking coroutine function.
  * `await` -> Pauses the current task until the network I/O completes, freeing Python to run other queued tasks.
  * `asyncio.gather()` -> Runs multiple coroutines in parallel and collects all results together.

8. Triage Filtering, Data Enrichment & JSON Export (Week 4, Part 3)

• Membership Filtering (in): Use if item.get("severity") in ["high", "critical"]: instead of multiple or conditions to cleanly match multiple priority levels in a single check.

• Dictionary Enrichment: Add new context fields directly to matching dictionaries inside a loop (e.g., item["status"] = "open") before appending them to your output list.

• Reusable Pipeline Functions: Wrap filtering logic inside a dedicated function (def get_urgent_alerts(events):) that returns a clean list, keeping business logic separate from raw input data and file I/O.

• Safe File Export (with open + json.dump):
	• with open("W4/urgent_alerts.json", "w") as file: opens or creates the target file in write mode ("w") and automatically closes it when finished.
	• json.dump(urgent_alerts, file, indent=4) converts the Python list of dictionaries into formatted, human-readable JSON text on disk.

9. FDE Interview Talking Point (Week 4)
When building automated alert or log triage pipelines, I decouple ingestion from filtering by encapsulating severity checks and metadata enrichment inside pure Python functions, then serialize structured JSON outputs with context managers (with open) so downstream dashboards or ticketing systems receive clean, reliable payloads.


## Week 4: Phase 1 Capstone Mini-Project (`W4/mini_triage.py`)

### 1. End-to-End Pipeline Architecture
1. **Fetch (`requests.get` + `.json()`):** Pull live JSON issue events from GitHub's REST API (`timeout=5`).
2. **Triage Loop (`for item in data[:5]:`):** Safely unpack nested fields (`item.get("user", {}).get("login", "unknown")`) and classify into `CRITICAL` (`comments > 0`) vs. `LOW`.
3. **Report Export (`json.dump`):** Write the cleaned list of dictionaries to `W4/triage_report.json` with `indent=2` using a `with open(..., "w", encoding="utf-8")` context manager.

### 2. FDE Interview Talking Point (Phase 1 Summary)
- *"I built an automated Python triage pipeline (`W4/mini_triage.py`) that ingests live REST API JSON payloads, defensively parses nested user and activity fields, classifies high-priority events, and exports formatted JSON reports inside an isolated `venv` repository."*


Week 5: LLM APIs, System Prompts & Automated Evals


1. The 6-Step LLM API Pipeline (W5/llm_client.py)

1. Load Secret Key (load_dotenv(override=True)): Reads LLM_API_KEY from .env so API keys never leak into GitHub. override=True forces Python to reload updated .env values even inside an open terminal.
2. Build Endpoint URL: Points to https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=....
3. Pack Request payload (3 Slots):
	• systemInstruction: Permanent SOC role & output contract ("Classify strictly as MALICIOUS, SUSPICIOUS, or CLEAN. Return valid JSON only.").
	• contents: The dynamic email telemetry/alert to analyze right now.
	• generationConfig: temperature: 0 (deterministic, zero random guessing) + responseMimeType: "application/json" (forces structured JSON output).
4. Send HTTP POST (requests.post): Sends the JSON parcel over HTTPS with timeout=80 and checks if not response.ok: to print exact API error details (400 bad field name, 429 daily free-tier quota per model, 503 temporary server load).
5. Unpack Nested Reply: Extracts the text string via response.json()["candidates"][0]["content"]["parts"][0]["text"].
6. Parse JSON (json.loads): Converts the raw JSON string into a Python dictionary (triage["verdict"], triage["mitre_technique"], triage["action"]) to drive automated SOAR actions.

2. Prompt Engineering & Security Guardrails

• Role + Output Contract: Locking systemInstruction + responseMimeType: "application/json" prevents chatty prose that would crash downstream parsers.
• Few-Shot Telemetry Examples: Showing labeled examples (T1566.002 phishing link vs. CLEAN invoice) teaches the model to classify unseen alerts accurately (e.g., mapping .iso attachments to T1566.001).

3. Automated Prompt Evals (W5/eval_runner.py)

• Why Evals Matter: Changing a single word in a system prompt can break JSON formatting or misclassify threats.
• How It Works: Loops over a labeled golden dataset (alert + expected verdict), calls the LLM for each test case, and scores ai_verdict == test["expected"] to measure Accuracy % before deploying prompt updates.
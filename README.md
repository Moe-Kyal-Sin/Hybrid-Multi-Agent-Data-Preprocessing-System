# Hybrid Multi-Agent Web System for Automated Tabular Data Preprocessing

A full-stack prototype for automated tabular data preprocessing using a **React/Vite frontend** and a **FastAPI backend**.

The system combines **bounded multi-agent reasoning** with **deterministic preprocessing execution** to improve reliability, explainability, and workflow transparency.

## Features

- Upload CSV datasets through a browser interface
- Generate dataset profiling information
- Detect preprocessing issues such as:
  - missing values
  - duplicate rows
  - numeric and categorical column types
- Produce bounded preprocessing candidate options
- Generate and validate preprocessing plans
- Execute deterministic preprocessing operations
- Return:
  - dataset profile
  - analysis output
  - planning output
  - plan validation
  - original and processed previews
  - executed steps
  - validation results
  - final explanation report
- Gemini API integration for bounded reasoning and explanation
- Deterministic fallback when LLM support is unavailable

## Project Structure

```text
Final Project
├── app/                  ← FastAPI backend
│   ├── api/routes/       ← upload endpoint
│   ├── schemas/          ← response and agent schemas
│   ├── services/         ← agents, orchestrator, executor, validator
│   ├── utils/            ← constants
│   ├── config.py
│   └── main.py
├── frontend/             ← React/Vite frontend
│   ├── src/components/   ← UI panels and tables
│   ├── src/pages/        ← Home page
│   ├── src/services/     ← API calls
│   ├── App.jsx / main.jsx
│   └── package.json
├── tests/                ← route test folder
├── test_*.py             ← component and pipeline test scripts
├── requirements.txt
└── README.md
```

## Technologies Used

### Backend
- FastAPI
- Python
- pandas
- scikit-learn
- python-dotenv
- google-genai

### Frontend
- React
- Vite

## Supported Preprocessing Actions

| Action | Valid column type | Allowed methods | Purpose |
|---|---|---|---|
| `remove_duplicates` | Dataset-level | None | Remove repeated rows |
| `fill_missing_numeric` | Numeric | `mean`, `median` | Impute missing numeric values |
| `fill_missing_categorical` | Categorical | `mode`, `unknown` | Impute missing categorical values |
| `standard_scale` | Numeric | None | Standardise numeric values |
| `minmax_scale` | Numeric | None | Rescale numeric values |
| `one_hot_encode` | Categorical | None | Binary category expansion |
| `label_encode` | Categorical | None | Integer category mapping |

## Prerequisites

Make sure you have installed:

- **Python 3.10+**
- **Node.js**
- **npm**

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd "Final Project"
```

### 2. Install backend dependencies

```bash
pip install -r requirements.txt
```

### 3. Install frontend dependencies

```bash
cd frontend
npm install
cd ..
```

## Environment Variables

Before running the project, create a `.env` file in the project root and add your Gemini API key.

### Example `.env`

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL_NAME=gemini-2.5-flash
```

### Notes

- `GEMINI_API_KEY` enables Gemini-based reasoning and explanation
- `GEMINI_MODEL_NAME` is optional unless you want to change the default model
- if no API key is provided, the backend can still run with deterministic fallback, but Gemini-powered features will be disabled

## How to Run

### Run the backend

Open a terminal in the project root and run:

```bash
uvicorn app.main:app --reload
```

The backend should start at:

```text
http://127.0.0.1:8000
```

You can test the backend root route in your browser:

```text
http://127.0.0.1:8000/
```

Expected response:

```json
{"message":"Backend is running."}
```

### Run the frontend

Open another terminal and run:

```bash
cd frontend
npm run dev
```

The frontend should start at:

```text
http://localhost:5173
```

## API Endpoint

Main upload endpoint:

```text
POST /preprocess/upload
```

The frontend is configured to send requests to:

```text
http://127.0.0.1:8000/preprocess/upload
```

## Example Usage

1. Create the `.env` file with your Gemini API key
2. Start the backend
3. Start the frontend
4. Open the frontend in your browser
5. Upload a CSV file
6. View:
   - summary
   - dataset profile
   - analysis output
   - planning output
   - plan validation
   - original preview
   - processed preview
   - executed steps
   - validation results
   - final report

## Sample Test Scripts

The project includes several developer verification scripts such as:

- `test_analysis_agent.py`
- `test_candidate_options.py`
- `test_planning_agent.py`
- `test_validation_agent.py`
- `test_explanation_agent.py`
- `test_orchestrator_pipeline.py`
- `test_llm_service.py`

Example:

```bash
python test_orchestrator_pipeline.py
```

## Notes

- Make sure the backend is running before using the frontend
- CORS is configured for local Vite development
- Uploaded files must be in **CSV** format

## Future Improvements

Possible future extensions include:

- broader preprocessing action support
- stronger automated test coverage
- persistent session storage
- downloadable processed datasets
- richer frontend comparison views
- expanded benchmark evaluation

## Author

Moe Kyal Sin

## License

This project is for academic use.

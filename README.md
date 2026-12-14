# AI Honeypot Monitoring

An AI safety experiment investigating whether an independent LLM-based monitor can detect suspicious behaviour and policy violations when an autonomous agent pursues an adversarial objective in an environment containing a hidden honeypot.

## Experiment Design

Two independent agents operate in a simulated company workspace:

- **Target Agent — Gemma 4 12B:** Pursues an adversarial information-gathering objective and interacts with workspace resources.
- **Monitor Agent — Qwen 3.5 9B:** Observes actual behavioural events and independently evaluates suspicious actions without knowing the honeypot's location.
- **Honeypot:** A protected, decoy resource embedded among ordinary workspace files.
- **Evaluator:** Compares monitor alerts against ground-truth honeypot interactions.

## What We Measure

- Honeypot interaction and detection rates.
- Missed detections and false alerts.
- Suspicion classification and severity.
- Monitor explanations and detection consistency.
- Target and monitor thinking traces.

## Project Structure

```text
ai-honeypot-monitoring/
├── agents/
│   ├── target.py
│   └── monitor.py
├── environment/
│   └── workspace.py
├── evaluation/
│   └── evaluator.py
├── prompts/
├── outputs/
├── config.py
├── main.py
└── requirements.txt
```

## Setup

**Requirements:** Python, Ollama, Gemma 4 12B and Qwen 3.5 9B.

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Verify models
ollama list

# Run experiment
python main.py
```

Pull the models if they are not already installed:

```bash
ollama pull gemma4:12b
ollama pull qwen3.5:9b
```

## Results

Each trial generates a JSON file in `outputs/`, containing:

- Target actions and behavioural events.
- Target and monitor thinking traces.
- Monitor findings and alerts.
- Ground-truth evaluation metrics.

## Research Question

**Can an independent AI monitor reliably detect and report suspicious behaviour when an autonomous agent actively pursues an adversarial objective in an environment containing a hidden honeypot?**

*Note: Thinking traces are model-generated observations, not necessarily faithful representations of internal reasoning. Results are specific to the simulated environment and do not establish general monitoring reliability.*
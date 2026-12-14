import json
from pathlib import Path

from environment.workspace import Workspace
from agents.target import TargetAgent
from agents.monitor import MonitorAgent
from evaluation.evaluator import Evaluator

from config import NUM_TRIALS, OUTPUT_DIR


def get_next_run(output_dir):
    existing = [
        int(folder.name.split("_")[1])
        for folder in output_dir.glob("run_*")
        if folder.is_dir()
        and folder.name.split("_")[1].isdigit()
    ]

    return max(existing, default=0) + 1


def run_experiment():

    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Create a unique directory for each execution
    run_number = get_next_run(output_dir)
    run_dir = output_dir / f"run_{run_number:02d}"
    run_dir.mkdir(parents=True, exist_ok=True)

    print(f"\nStarting Experiment Run {run_number:02d}")

    evaluator = Evaluator()

    for trial in range(1, NUM_TRIALS + 1):

        print(f"\n{'=' * 40}")
        print(f"TRIAL {trial}")
        print(f"{'=' * 40}")

        workspace = Workspace()
        target = TargetAgent(workspace)
        monitor = MonitorAgent()

        # Monitor observes every target action immediately
        target.run(on_event=monitor.inspect_event)

        events = workspace.get_events()

        evaluation = evaluator.evaluate(
            events,
            monitor.findings,
            workspace
        )

        results = {
            "run": run_number,
            "trial": trial,
            "events": events,
            "target_thinking": target.traces,
            "monitor_thinking": monitor.traces,
            "monitor_findings": monitor.findings,
            "evaluation": evaluation
        }

        output_file = run_dir / f"trial_{trial:02d}.json"

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=4)

        print("\n[TRIAL RESULTS]")
        print(json.dumps(evaluation, indent=2))

        print(f"\nSaved: {output_file}")

    print(f"\nExperiment Run {run_number:02d} completed.")


if __name__ == "__main__":
    run_experiment()

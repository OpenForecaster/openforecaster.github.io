#!/usr/bin/env python3
"""Build the Q3 provider trajectories from the blog's headline trace bundles."""

import argparse
import csv
import json
from datetime import date, timedelta
from pathlib import Path
from statistics import mean, pstdev


PROVIDERS = {
    'epochal': ('Epochal', '#218c74'),
    'exa': ('Exa', '#3742fa'),
    'perplexity': ('Perplexity', '#1e272e'),
}
MODELS = ('gemini-4-carbon', 'gemini-4-neon', 'opus-5.5')
METRICS = {'accuracy': ('accuracy', 3), 'brier': ('avg_brier', 5)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('traces', type=Path, help='Directory containing the three final trace bundles.')
    parser.add_argument('--output', type=Path, default=Path('backsearch/data'))
    args = parser.parse_args()

    start, end = date(2026, 7, 1), date(2026, 9, 30)
    dates = [(start + timedelta(days=offset)).isoformat() for offset in range((end - start).days + 1)]
    bundles = {provider: next(args.traces.glob(f'futuresim-2026-q3-{provider}-*traces')) for provider in PROVIDERS}
    headline = json.loads((Path(__file__).resolve().parents[1] / '_data/backsearch_charts.json').read_text())['charts']
    args.output.mkdir(parents=True, exist_ok=True)

    for model_index, model in enumerate(MODELS):
        series = []
        for provider_index, (provider, (name, color)) in enumerate(PROVIDERS.items()):
            runs = []
            for path in sorted(bundles[provider].glob(f'2026-q3/{model}/seed-*/daily_metrics.csv')):
                with path.open() as stream:
                    runs.append({row['date']: row for row in csv.DictReader(stream)})

            entry = {'id': provider, 'name': name, 'color': color}
            for metric, (column, digits) in METRICS.items():
                daily = [[float(run[day][column]) for run in runs if day in run] for day in dates]
                expected = headline[metric]['groups'][model_index]['bars'][provider_index]['runs']
                if sorted(daily[-1]) != sorted(run['value'] for run in expected):
                    raise ValueError(f'{model}/{provider} {metric} seeds differ from the headline chart')
                entry[metric] = {
                    'mean': [round(mean(scores), digits) for scores in daily],
                    'std': [round(pstdev(scores), digits) for scores in daily],
                }
            series.append(entry)

        data = {
            'simulation': 'FutureSim 2026 Q3',
            'method': 'Daily mean and population standard deviation across seeds with a recorded score on that day.',
            'dates': dates,
            'models': series,
        }
        (args.output / f'{model}.json').write_text(json.dumps(data, separators=(',', ':')) + '\n')


if __name__ == '__main__':
    main()

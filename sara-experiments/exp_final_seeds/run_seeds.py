# exp_final_seeds: the final agent of Assignment2-final.ipynb (make_my_harness), 3 seeds, T=0.7, normal and hard week.
# Run 4/12/2026 on gpt-4o-mini (Sara). Output: output.txt and seed_scores.json in this folder.
# The notebook is only READ: this script executes copies of its setup and harness cells, so its outputs stay unchanged.
# Usage, from the repository root:  .venv/Scripts/python sara-experiments/exp_final_seeds/run_seeds.py
# Note: rerunning makes new API calls, so scores may differ slightly from output.txt.
import json, os
import matplotlib
matplotlib.use('Agg')
from dotenv import load_dotenv

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
load_dotenv(os.path.join(REPO, '.env'))          # each person's own API key

nb = json.load(open(os.path.join(REPO, 'Assignment2-final.ipynb'), encoding='utf-8'))
g = {'__name__': '__main__'}
for i in (4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 18, 20, 25):   # setup + harness only, no evaluations
    exec(compile(''.join(nb['cells'][i]['source']), f'cell{i}', 'exec'), g)

src40 = ''.join(nb['cells'][40]['source'])                    # exp_gate_vs_prompt_hard
exec(src40[:src40.index('print_results')], g)                 # defines HARD_WEEK only

ev, H = g['evaluate'], g['make_my_harness']
res = {'normal': ev(H(), seeds=(0, 1, 2), temperature=0.7),
       'hard': ev(H(), days=g['HARD_WEEK'], seeds=(0, 1, 2), temperature=0.7)}
for name, r in res.items():
    print(f'\n===== final agent, {name} week, seeds 0-2, T=0.7')
    g['print_results']({name: r})
    for s, sc in zip((0, 1, 2), g['scores'](r)):
        print('seed', s, sc)
json.dump({k: g['scores'](v) for k, v in res.items()}, open(os.path.join(HERE, 'seed_scores.json'), 'w'), indent=1)

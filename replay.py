import sys
from pathlib import Path
import pandas as pd
from scipy import stats
root = Path(sys.argv[1]); cutoff = pd.Timestamp('2026-07-01', tz='UTC')
def read(name): return pd.read_csv(root / (name+'.csv'))
def pilot(df): return df[pd.to_datetime(df.created_at,utc=True,format='mixed') < cutoff]
a=pilot(read('progress_summary')); i=pilot(read('ai_interactions')); l=read('llm_evaluations'); l=l[l.ai_interaction_id.isin(i.interaction_id)]
p=a[['pre_score','post_score']].dropna()
criteria=['conceptual_accuracy','answer_relevance','pedagogical_clarity','scaffolding_quality','qiskit_alignment','reflection_support','personalization']
print('Accounts, pre, post:',len(a),a.pre_done.sum(),a.post_done.sum())
print('Matched, means:',len(p),p.mean().to_dict()); print('Mean gain:',(p.post_score-p.pre_score).mean()); print('Paired t:',stats.ttest_rel(p.post_score,p.pre_score))
print('Interactions:',len(i),i.provider.value_counts().to_dict()); print('LPQS n, mean, all-midpoint:',len(l),l.pedagogical_quality_score.mean(),l[criteria].eq(3).all(axis=1).sum())

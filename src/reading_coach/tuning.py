"""Systematic tuning of the recommender (notebook 08).

The classifier is tuned on its own in notebook 06 (GridSearchCV on AUC). The settings around it
decide what the student finally sees, so they are tuned on the advice itself: for one setting at
a time, the model is trained on the oldest 75% of the interactions and its advice is compared
with what the student liked later (the same split in time as evaluation.py).

Two kinds of metrics per setting:

* ranking metrics over the whole catalog (evaluation.evaluate_rankings): how well the model sorts;
* advice metrics on the 5 titles the app really shows (model.recommend, after the level filter
  and the variety step): hits, how similar the 5 titles are to each other, and how much of the
  catalog is shown to at least one student.

Every sweep is saved in reports/tuning, so the notebook opens fast. Delete a file to compute
that sweep again (a sweep takes about a minute).
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from . import config
from .evaluation import HYBRID, evaluate_rankings, make_scorers
from .hybrid import HybridRecommender

# The settings the model uses now. The sweeps check each of them.
CURRENT = {
    "diversity": 0.25,
    "knn_neighbours": 10,
    "interest_min_lift": 2.0,
    "narrower_depth": 1,
    "max_level_gap": 1.0,
    "respect_material_types": True,
    "topic_bonus": 0.05,
}


@dataclass
class SplitData:
    materials: pd.DataFrame
    students: pd.DataFrame
    train: pd.DataFrame
    test: pd.DataFrame


def advice_metrics(model: HybridRecommender, data: SplitData, n: int = 5) -> dict:
    """Metrics on the advice the app shows: model.recommend, as the API calls it."""
    train_by_student = data.train.groupby("student_id")
    test_by_student = data.test.groupby("student_id")
    hits: list[float] = []
    precisions: list[float] = []
    similarities: list[float] = []
    on_topic: list[float] = []
    shown: set[str] = set()
    for _, student in data.students.iterrows():
        sid = student["student_id"]
        own = train_by_student.get_group(sid) if sid in train_by_student.groups else data.train.iloc[0:0]
        history = dict(zip(own["catalog_code"], own["preference_score"]))
        advice = model.recommend(model.profile_of(student), history, n=n)
        codes = [item.catalog_code for item in advice]
        on_topic.append(float(np.mean([item.features["interest_hits"] > 0 for item in advice])) if advice else 0.0)
        shown.update(codes)
        positions = [model.content.index[code] for code in codes]
        if len(positions) > 1:
            pairs = model.item_similarity[np.ix_(positions, positions)]
            similarities.append(float(pairs[np.triu_indices(len(positions), k=1)].mean()))
        if sid in test_by_student.groups:
            own_test = test_by_student.get_group(sid)
            relevant = set(own_test.loc[own_test["positive"] == 1, "catalog_code"])
            if relevant:
                found = len(relevant & set(codes))
                hits.append(float(found > 0))
                precisions.append(found / n)
    return {
        "advice_hitrate@5": float(np.mean(hits)),
        "advice_precision@5": float(np.mean(precisions)),
        "similarity_within_advice": float(np.mean(similarities)),
        "share_about_own_subjects": float(np.mean(on_topic)),
        "catalog_coverage": len(shown) / len(model.materials),
    }


def evaluate_setting(data: SplitData, **settings) -> dict:
    """Trains a model with these settings and returns its ranking and advice metrics."""
    model = HybridRecommender(**settings).fit(data.materials, data.students, data.train)
    scorer = make_scorers(model, data.train, data.students)[HYBRID]
    row = evaluate_rankings({HYBRID: scorer}, model, data.students, data.train, data.test).iloc[0].to_dict()
    row.update(advice_metrics(model, data))
    return {name: round(value, 3) for name, value in row.items()}


def sweep(
    data: SplitData,
    parameter: str,
    values: Iterable,
    directory: Path = config.TUNING_DIR,
    log=print,
) -> pd.DataFrame:
    """One setting at a time, the others at their current value. Cached as csv."""
    path = directory / f"{parameter}.csv"
    if path.exists():
        return pd.read_csv(path).set_index(parameter)
    rows = []
    for value in values:
        log(f"{parameter} = {value}")
        settings = {**CURRENT, parameter: value}
        rows.append({parameter: value, **evaluate_setting(data, **settings)})
    table = pd.DataFrame(rows).set_index(parameter)
    directory.mkdir(parents=True, exist_ok=True)
    table.to_csv(path)
    return table


def before_and_after(data: SplitData, directory: Path = config.TUNING_DIR) -> pd.DataFrame:
    """The model with plain settings next to the tuned model. Cached as csv.

    Before: a random forest with the scikit-learn defaults, no variety step, no synonyms.
    After: the settings the model uses now (CURRENT, plus the forest of notebook 06).
    """
    path = directory / "before_and_after.csv"
    if path.exists():
        return pd.read_csv(path).set_index("model")
    plain = {
        **CURRENT,
        "classifier": RandomForestClassifier(random_state=config.RANDOM_STATE, n_jobs=-1),
        "diversity": 0.0,
        "narrower_depth": 0,
    }
    table = pd.DataFrame(
        [
            {"model": "Before tuning", **evaluate_setting(data, **plain)},
            {"model": "After tuning", **evaluate_setting(data, **CURRENT)},
        ]
    ).set_index("model")
    directory.mkdir(parents=True, exist_ok=True)
    table.to_csv(path)
    return table

def adjudication_queue(reviewers, minimum_reviewers=2):
    error = 'Relectures invalides / Invalid reviews / Revisiones inválidas'
    if (not isinstance(reviewers, dict) or not reviewers or len(reviewers) > 100
            or type(minimum_reviewers) is not int or not 2 <= minimum_reviewers <= 100):
        raise ValueError(error)
    by_record = {}
    for reviewer, labels in reviewers.items():
        if not isinstance(reviewer, str) or not reviewer or not isinstance(labels, dict):
            raise ValueError(error)
        for key, value in labels.items():
            if not isinstance(key, str) or not key or value is not None and type(value) is not bool:
                raise ValueError(error)
            votes = by_record.setdefault(key, {})
            if len(by_record) > 100000:
                raise ValueError(error)
            if value is not None:
                votes[reviewer] = value
    rows = []
    for key in sorted(by_record):
        votes = by_record[key]
        values = list(votes.values())
        conflict = len(set(values)) > 1
        complete = len(values) >= minimum_reviewers
        rows.append({
            'id': key, 'votes': votes, 'reviewers_with_labels': len(values),
            'conflict': conflict, 'consensus': values[0] if complete and not conflict else None,
            'needs_adjudication': conflict, 'needs_more_reviews': not complete,
        })
    return {'rows': rows, 'majority_vote_applied': False, 'provider_calls': 0}

const BONDS = ['value', 'data', 'authority', 'ownership', 'adoption'];

const LABELS = {
  value: 'business value',
  data: 'data readiness',
  authority: 'human authority',
  ownership: 'production ownership',
  adoption: 'adoption path'
};

export function evaluateUseCase(scores) {
  if (!scores || BONDS.some((bond) => !(bond in scores))) {
    throw new TypeError('Expected five integer scores: value, data, authority, ownership, and adoption.');
  }

  for (const bond of BONDS) {
    if (!Number.isInteger(scores[bond]) || scores[bond] < 1 || scores[bond] > 5) {
      throw new RangeError('Every bond score must be an integer between 1 and 5.');
    }
  }

  const weakestBond = BONDS.reduce((weakest, bond) => (
    scores[bond] < scores[weakest] ? bond : weakest
  ), BONDS[0]);

  if (scores.authority <= 1) {
    return {
      mode: 'hold',
      rationale: 'Hold until human authority, review, and escalation boundaries are explicit.',
      weakestBond
    };
  }

  if (scores.ownership <= 1) {
    return {
      mode: 'hold',
      rationale: 'Hold until a production owner can sustain reliability, integration, and change control.',
      weakestBond
    };
  }

  if (BONDS.every((bond) => scores[bond] >= 4)) {
    return {
      mode: 'embed',
      rationale: 'The fit contract is explicit enough to enter a production partnership with Data & Analytics and IT.',
      weakestBond
    };
  }

  if (scores.value >= 4 && scores.data >= 3 && scores.authority >= 3) {
    return {
      mode: 'prototype',
      rationale: `Run the smallest useful proof while strengthening ${LABELS[weakestBond]}.`,
      weakestBond
    };
  }

  return {
    mode: 'discover',
    rationale: `Clarify the workflow baseline and strengthen ${LABELS[weakestBond]} before building.`,
    weakestBond
  };
}

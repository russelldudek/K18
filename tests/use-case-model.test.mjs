import test from 'node:test';
import assert from 'node:assert/strict';
import { evaluateUseCase } from '../use-case-model.js';

test('recommends embed when every operating bond is strong', () => {
  assert.deepEqual(evaluateUseCase({ value: 5, data: 4, authority: 5, ownership: 4, adoption: 4 }), {
    mode: 'embed',
    rationale: 'The fit contract is explicit enough to enter a production partnership with Data & Analytics and IT.',
    weakestBond: 'data'
  });
});

test('recommends prototype when value and data are credible but adoption is incomplete', () => {
  const result = evaluateUseCase({ value: 5, data: 4, authority: 4, ownership: 3, adoption: 2 });
  assert.equal(result.mode, 'prototype');
  assert.equal(result.weakestBond, 'adoption');
});

test('recommends discover when the problem or baseline is still weak', () => {
  const result = evaluateUseCase({ value: 2, data: 2, authority: 4, ownership: 3, adoption: 3 });
  assert.equal(result.mode, 'discover');
  assert.equal(result.weakestBond, 'value');
});

test('recommends hold when human authority is not explicit', () => {
  const result = evaluateUseCase({ value: 5, data: 5, authority: 1, ownership: 5, adoption: 5 });
  assert.equal(result.mode, 'hold');
  assert.match(result.rationale, /human authority/i);
});

test('recommends hold when no production owner exists', () => {
  const result = evaluateUseCase({ value: 5, data: 5, authority: 5, ownership: 1, adoption: 5 });
  assert.equal(result.mode, 'hold');
  assert.match(result.rationale, /production owner/i);
});

test('rejects missing, fractional, or out-of-range scores', () => {
  assert.throws(() => evaluateUseCase({ value: 5, data: 4, authority: 3, ownership: 2 }), /five integer scores/i);
  assert.throws(() => evaluateUseCase({ value: 5, data: 4.5, authority: 3, ownership: 2, adoption: 1 }), /between 1 and 5/i);
  assert.throws(() => evaluateUseCase({ value: 6, data: 4, authority: 3, ownership: 2, adoption: 1 }), /between 1 and 5/i);
});

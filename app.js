import { evaluateUseCase } from './use-case-model.js';

const scenarios = {
  ecommerce: {
    name: 'eCommerce decision brief',
    description: 'Turn a trusted performance signal into a concise decision brief with source links and a named human decision owner.',
    scores: { value: 5, data: 4, authority: 4, ownership: 3, adoption: 3 }
  },
  creative: {
    name: 'creative claim review',
    description: 'Assist review of product-claim language against approved evidence while creative and legal owners retain final authority.',
    scores: { value: 4, data: 3, authority: 5, ownership: 2, adoption: 3 }
  },
  operations: {
    name: 'operations exception triage',
    description: 'Summarize a cross-system exception, attach evidence, and route the next action to an accountable operator.',
    scores: { value: 5, data: 3, authority: 4, ownership: 4, adoption: 4 }
  },
  finance: {
    name: 'finance close narrative',
    description: 'Draft a sourced variance narrative for finance review without allowing the model to approve, post, or alter the underlying record.',
    scores: { value: 4, data: 4, authority: 5, ownership: 4, adoption: 2 }
  }
};

const labels = {
  value: 'business value',
  data: 'data readiness',
  authority: 'human authority',
  ownership: 'production ownership',
  adoption: 'adoption path'
};

const tabs = [...document.querySelectorAll('[data-scenario]')];
const sliders = [...document.querySelectorAll('[data-bond]')];
const field = document.querySelector('#molecule-field');
const modeBadge = document.querySelector('#mode-badge');
const fieldMode = document.querySelector('#field-mode');
const resultTitle = document.querySelector('#result-title');
const resultRationale = document.querySelector('#result-rationale');
const fieldRationale = document.querySelector('#field-rationale');

function currentScores() {
  return Object.fromEntries(sliders.map((slider) => [slider.dataset.bond, Number(slider.value)]));
}

function renderDecision() {
  const result = evaluateUseCase(currentScores());
  const mode = result.mode[0].toUpperCase() + result.mode.slice(1);
  const weakest = labels[result.weakestBond];

  for (const slider of sliders) {
    document.querySelector(`#${slider.dataset.bond}-output`).value = `${slider.value} / 5`;
  }

  field.className = `molecule-field mode-${result.mode}`;
  modeBadge.textContent = mode;
  fieldMode.textContent = mode;
  resultTitle.textContent = `${mode} • ${result.mode === 'embed' ? 'production partnership' : `strengthen ${weakest}`}`;
  resultRationale.textContent = result.rationale;
  fieldRationale.textContent = result.rationale;
}

function selectScenario(tab) {
  for (const candidate of tabs) {
    const selected = candidate === tab;
    candidate.setAttribute('aria-selected', String(selected));
    candidate.tabIndex = selected ? 0 : -1;
  }

  const scenario = scenarios[tab.dataset.scenario];
  document.querySelector('#scenario-name').textContent = scenario.name;
  document.querySelector('#scenario-description').textContent = scenario.description;
  document.querySelector('#field-scenario').textContent = scenario.name;

  for (const slider of sliders) slider.value = scenario.scores[slider.dataset.bond];
  renderDecision();
}

tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => selectScenario(tab));
  tab.addEventListener('keydown', (event) => {
    let nextIndex = index;
    if (event.key === 'ArrowRight') nextIndex = (index + 1) % tabs.length;
    if (event.key === 'ArrowLeft') nextIndex = (index - 1 + tabs.length) % tabs.length;
    if (event.key === 'Home') nextIndex = 0;
    if (event.key === 'End') nextIndex = tabs.length - 1;
    if (nextIndex !== index) {
      event.preventDefault();
      tabs[nextIndex].focus();
      selectScenario(tabs[nextIndex]);
    }
  });
});

sliders.forEach((slider) => slider.addEventListener('input', renderDecision));
renderDecision();

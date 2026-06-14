const valueA = document.getElementById('valueA');
const valueB = document.getElementById('valueB');
const expressionEl = document.getElementById('expression');
const resultEl = document.getElementById('result');

async function calculate(op) {
  const a = parseFloat(valueA.value);
  const b = parseFloat(valueB.value);

  const response = await fetch('/api/calc', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ a, b, op }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Unable to calculate.' }));
    expressionEl.textContent = error.detail || 'Calculation error.';
    resultEl.textContent = '—';
    return;
  }

  const data = await response.json();
  expressionEl.textContent = data.expression;
  resultEl.textContent = data.result;
}

document.querySelectorAll('[data-op]').forEach((button) => {
  button.addEventListener('click', () => calculate(button.dataset.op));
});

/* A switch shows one chart at a time; its charts share the highlighted provider. */
const switches = [...document.querySelectorAll('[data-backsearch-switch]')];

for (const root of switches) {
  const buttons = [...root.querySelectorAll('[data-backsearch-show]')];
  const panels = [...root.querySelectorAll('[data-backsearch-panel]')];

  for (const button of buttons) {
    button.addEventListener('click', () => {
      for (const option of buttons) option.setAttribute('aria-pressed', String(option === button));
      for (const panel of panels) panel.hidden = panel.dataset.backsearchPanel !== button.dataset.backsearchShow;
    });
  }
}

const charts = [...document.querySelectorAll('[data-backsearch-chart]')].filter((chart) => !chart.closest('[data-backsearch-switch]'));

for (const root of [...switches, ...charts]) {
  const legend = [...root.querySelectorAll('[data-backsearch-highlight]')];
  const bars = [...root.querySelectorAll('[data-backsearch-bar]')];
  let highlighted = null;

  for (const button of legend) {
    button.addEventListener('click', () => {
      const provider = button.dataset.backsearchHighlight;
      highlighted = highlighted === provider ? null : provider;
      for (const option of legend) {
        option.setAttribute('aria-pressed', String(option.dataset.backsearchHighlight === highlighted));
      }
      for (const bar of bars) {
        bar.toggleAttribute('data-muted', highlighted !== null && bar.dataset.backsearchBar !== highlighted);
      }
    });
  }
}

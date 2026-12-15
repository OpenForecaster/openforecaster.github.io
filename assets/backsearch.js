for (const chart of document.querySelectorAll('[data-backsearch-chart]')) {
  const legend = [...chart.querySelectorAll('[data-backsearch-highlight]')];
  const bars = [...chart.querySelectorAll('[data-backsearch-bar]')];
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

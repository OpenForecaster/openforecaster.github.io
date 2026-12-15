for (const chart of document.querySelectorAll('[data-backsearch-chart]')) {
  const legend = [...chart.querySelectorAll('[data-backsearch-highlight]')];
  const bars = [...chart.querySelectorAll('[data-backsearch-bar]')];
  const readout = chart.querySelector('[data-backsearch-readout]');
  let highlighted = null;

  function show(detail) {
    readout.textContent = detail;
  }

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
      show(highlighted ? `${button.textContent.trim()} highlighted.` : 'Showing all providers.');
    });
  }

  for (const bar of bars) {
    const showBar = () => show(bar.dataset.detail);
    for (const event of ['pointerenter', 'focus', 'click']) {
      bar.addEventListener(event, showBar);
    }
  }
}

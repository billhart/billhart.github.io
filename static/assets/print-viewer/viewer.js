const viewport = document.querySelector('#print-image');
const status = document.querySelector('#viewer-status');
const controls = document.querySelector('[aria-label="Image controls"]');
const options = JSON.parse(viewport.dataset.zoomify);

const viewer = OpenSeadragon({
  element: viewport,
  showNavigationControl: false,
  showNavigator: false,
  visibilityRatio: 1,
  constrainDuringPan: true,
  maxZoomPixelRatio: 1,
  immediateRender: true,
  drawer: 'canvas',
  tileSources: { type: 'zoomifytileservice', ...options }
});

viewer.addOnceHandler('tile-drawn', () => {
  status.hidden = true;
  controls.disabled = false;
});
viewer.addHandler('open-failed', () => {
  status.hidden = false;
  status.textContent = 'The print could not load. Try reloading this page.';
});
viewer.addHandler('tile-load-failed', () => {
  status.hidden = false;
  status.textContent = 'Some image tiles could not load. Try reloading this page.';
});

function zoom(factor) {
  viewer.viewport.zoomBy(factor).applyConstraints();
}

document.querySelector('#zoom-in').addEventListener('click', () => zoom(1.5));
document.querySelector('#zoom-out').addEventListener('click', () => zoom(1 / 1.5));
document.querySelector('#zoom-reset').addEventListener('click', () => viewer.viewport.goHome());

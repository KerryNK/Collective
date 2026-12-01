(() => {
  const logoImages = document.querySelectorAll('[data-kaeloa-logo]');
  if (!logoImages.length) return;

  fetch(new URL('../', window.location.href))
    .then((response) => {
      if (!response.ok) throw new Error('Unable to load the homepage logo.');
      return response.text();
    })
    .then((html) => {
      const logoData = html.match(/const LOGO='(data:image\/png;base64,[^']+)'/);
      if (!logoData) throw new Error('Homepage logo data was not found.');
      logoImages.forEach((image) => {
        image.src = logoData[1];
      });
    })
    .catch((error) => console.error(error));
})();

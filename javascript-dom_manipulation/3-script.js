// Toggles the class of the header element between red and green when the user clicks on the tag with id toggle_header
document.querySelector('#toggle_header').addEventListener('click', function () {
  const header = document.querySelector('header');

  if (header.classList.contains('red')) {
    header.classList.remove('red');
    header.classList.add('green');
  } else {
    header.classList.remove('green');
    header.classList.add('red');
  }
});

// Fetches the character name from the Star Wars API and displays it in the tag with id character
fetch('https://swapi-api.hbtn.io/api/people/5/?format=json')
  .then(function (response) {
    return response.json();
  })
  .then(function (data) {
    document.querySelector('#character').textContent = data.name;
  });
  
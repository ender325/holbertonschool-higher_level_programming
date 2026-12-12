// Fetches the titles of all Star Wars movies and lists them in the ul with id list_movies
fetch('https://swapi-api.hbtn.io/api/films/?format=json')
  .then(function (response) {
    return response.json();
  })
  .then(function (data) {
    const list = document.querySelector('#list_movies');

    data.results.forEach(function (movie) {
      const item = document.createElement('li');
      item.textContent = movie.title;
      list.appendChild(item);
    });
  });
  
// Adds a li element with the text Item to the ul with class my_list when the user clicks on the element with id add_item
document.querySelector('#add_item').addEventListener('click', function () {
  const item = document.createElement('li');
  item.textContent = 'Item';
  document.querySelector('.my_list').appendChild(item);
});

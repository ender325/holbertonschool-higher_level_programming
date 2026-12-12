// Adds, removes and clears li elements from the list when the user clicks
document.addEventListener('DOMContentLoaded', function () {
  // The task says id my_list but the test file uses class my_list, so both work
  const list = document.querySelector('#my_list, .my_list');

  document.querySelector('#add_item').addEventListener('click', function () {
    const item = document.createElement('li');
    item.textContent = 'Item';
    list.appendChild(item);
  });

  document.querySelector('#remove_item').addEventListener('click', function () {
    const last = list.lastElementChild;
    if (last) {
      list.removeChild(last);
    }
  });

  document.querySelector('#clear_list').addEventListener('click', function () {
    list.textContent = '';
  });
});

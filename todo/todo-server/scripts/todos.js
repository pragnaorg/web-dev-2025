const API = 'http://localhost:8080';

async function fetchTodos() {
  const res = await fetch(API);
  const todos = await res.json();
  const list = document.getElementById('todoList');
  list.innerHTML = '';
  todos.forEach(todo => {
    const li = document.createElement('li');
    li.textContent = todo.text;
    li.onclick = () => deleteTodo(todo.id);
    list.appendChild(li);
  });
}

async function addTodo() {
  const text = document.getElementById('todoText').value;
  const todo = { id: Date.now(), text };
  await fetch(API, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(todo)
  });
  fetchTodos();
}

async function deleteTodo(id) {
  await fetch(API, {
    method: 'DELETE',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ id })
  });
  fetchTodos();
}

fetchTodos();
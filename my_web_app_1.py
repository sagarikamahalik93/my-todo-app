import streamlit as st
import functions as func

FILEPATH = "todos.txt"
todos = func.get_todos(FILEPATH)


def add_todo():
    new_todo = st.session_state["new_todo"] + "\n"
    todos.append(new_todo)
    func.write_todos(todos, FILEPATH)


def complete_todo():
    completed_todo = st.session_state["complete_todo"]
    todos.remove(completed_todo)
    func.write_todos(todos, FILEPATH)


st.title("My To-do App")
st.write("This app is to increase your productivity!")
st.subheader("To-dos")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        func.write_todos(todos, FILEPATH)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="",
              placeholder="Add a new to-do here",
              on_change=add_todo, key="new_todo")

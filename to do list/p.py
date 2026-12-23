import tkinter as tk 
from tkinter import messagebox

# Function to add task
def add_task():
    task = entry.get().strip()

    if task == "":
        messagebox.showerror("Error", "Please enter a task!")
    else:
        listbox.insert(tk.END, "• " + task)
        entry.delete(0, tk.END)
        messagebox.showinfo("Success", "Task added successfully!")


# Function to delete task
def delete_task():
    selected = listbox.curselection()

    if selected:
        listbox.delete(selected[0])


# Function to mark task as done
def mark_done():
    selected = listbox.curselection()

    if selected:
        index = selected[0]
        task = listbox.get(index)

        if task.startswith("• "):
            task = "✓ " + task[2:]
        elif task.startswith("✓ "):
            task = "• " + task[2:]

        listbox.delete(index)
        listbox.insert(index, task)


# Create main window
root = tk.Tk()
root.title("To Do List")
root.geometry("400x450")
root.config(bg="lavender")


# Heading
heading = tk.Label(
    root,
    text="MY TO DO LIST",
    font=("Arial", 22, "bold"),
    bg="lavender"
)
heading.pack(pady=20)


# Task input box
entry = tk.Entry(root, font=("Arial", 14), width=25)
entry.pack(pady=10)


# Add Task button
add_button = tk.Button(
    root,
    text="Add Task",
    command=add_task,
    font=("Arial", 12)
)
add_button.pack(pady=5)


# Display tasks
listbox = tk.Listbox(root, width=35, height=12, font=("Arial", 12))
listbox.pack(pady=15)


# Buttons frame
button_frame = tk.Frame(root, bg="lavender")
button_frame.pack(pady=5)


# Mark as Done button
done_button = tk.Button(
    button_frame,
    text="Mark as Done",
    command=mark_done,
    font=("Arial", 11)
)
done_button.pack(side=tk.LEFT, padx=5)


# Delete Task button
delete_button = tk.Button(
    button_frame,
    text="Delete Task",
    command=delete_task,
    font=("Arial", 11)
)
delete_button.pack(side=tk.LEFT, padx=5)


# Run application
root.mainloop()
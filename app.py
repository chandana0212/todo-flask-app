from flask import Flask, render_template, request, redirect

app = Flask(__name__)

FILE = "tasks.txt"


def read_tasks():
    try:
        with open(FILE, "r") as f:
            return f.read().splitlines()
    except:
        return []


def write_tasks(tasks):
    with open(FILE, "w") as f:
        f.write("\n".join(tasks))


@app.route("/")
def index():
    tasks = read_tasks()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    tasks = read_tasks()
    tasks.append(task)
    write_tasks(tasks)
    return redirect("/")


@app.route("/delete/<int:task_id>")
def delete(task_id):
    tasks = read_tasks()
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
        write_tasks(tasks)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
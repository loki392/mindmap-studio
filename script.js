function addTask(){

    let taskName =
    document.getElementById("taskInput").value;

    if(taskName==""){
        alert("Please enter a task");
        return;
    }

    let task =
    document.createElement("div");

    task.className = "task";
    task.innerHTML = taskName;

    document.getElementById("todo")
    .appendChild(task);

    document.getElementById("taskInput").value="";
}
import json
import os 
import sys 
from datetime import datetime

file = "tasks_cli.json"

def carregar_dados():
    if not os.path.exists(file):
        return []
    with open(file, "r", encoding="utf-8") as file_json:
        return json.load(file_json)


def salvar_dados(dados):
   with open(file, "w", encoding="utf-8") as file_json:
        json.dump(dados, file_json, ensure_ascii=False, indent=4)

def get_current_time():
    return datetime.now().isoformat()


def add_task(description):
    tasks = carregar_dados()   
    maior_id = 0
    for task in tasks:
        if task["id"] > maior_id:
            maior_id = task["id"]
    new_id = len(tasks) + 1
    now = get_current_time()
    new_task = {
        "id": new_id,
        "description": description,
        "status": "all",
        "createdAt": now,
        "updatedAt": now
    }
    tasks.append(new_task)
    salvar_dados(tasks)
    print("Task added successfully (ID: {new_id})")


def update_task(task_id, new_description,):
    tasks = carregar_dados()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description
            task["updatedAt"] = get_current_time()
            break
    salvar_dados(tasks)


def delete_task(task_id):
    tasks = carregar_dados()
    tasks_filtered = []
    for task in tasks:
        if task["id"] != task_id:
            tasks_filtered.append(task)
    salvar_dados(tasks_filtered)

def list_tasks(status_filtro=None):
    tasks = carregar_dados()
    for task in tasks:
        if status_filtro is None or task["status"] == status_filtro:
            print(f"ID: {task['id']}")
            print(f"Descrição: {task['description']}")
            print(f"Status: {task['status']}")



if __name__ == "__main__":
    if len(sys.argv) <2:
        print("Uso: python script.py <comando> [argumentos]")
        sys.exit(1)

    comando = sys.argv[1]

    if comando == "add":
        if len(sys.argv) >2:
            add_task(sys.argv[2])
        else:
            print("Erro: Forneça uma descrição para a tarefa.")

    elif comando == "update":
        task_id = int(sys.argv[2])
        new_description = sys.argv[3]
        update_task(task_id, new_description)

    elif comando == "delete":
        task_id = int(sys.argv[2])
        delete_task(task_id)

    elif comando == "mark-done":
        task_id = int(sys.argv[2])
        update_task(task_id, "done")

    elif comando == "list":
        if len(sys.argv) > 2:
            filtro = sys.argv[2]
            list_tasks(filtro)
        else:
            list_tasks()

else:
    print(f"Comando desconhecido: {comando}")



            
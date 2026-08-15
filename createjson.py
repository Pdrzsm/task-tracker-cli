import json


tasks =[{

    "id":"0",
    "description":"",
    "status":"",
    "createdAt":"",
    "updatedAt":""
}]

with open("tasks_cli.json","w", encoding="utf-8") as task_cli:
    json.dump(tasks, task_cli, ensure_ascii=False,)
    

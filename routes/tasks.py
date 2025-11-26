from flask import Blueprint, request, jsonify
from services.task_service import TaskService
from commands.task_commands import CreateTaskCommand, UpdateTaskCommand, DeleteTaskCommand, ListTasksCommand
from invoker.task_invoker import TaskInvoker

bp = Blueprint('tasks', __name__)
service = TaskService()
invoker = TaskInvoker()

@bp.route('/tasks', methods=['POST'])
def create_task():
    data = request.json
    cmd = CreateTaskCommand(service, data)
    result = invoker.run(cmd)
    return jsonify(result)

@bp.route('/tasks', methods=['GET'])
def list_tasks():
    cmd = ListTasksCommand(service)
    result = invoker.run(cmd)
    return jsonify(result)

@bp.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.json
    cmd = UpdateTaskCommand(service, task_id, data)
    result = invoker.run(cmd)
    return jsonify(result)

@bp.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    cmd = DeleteTaskCommand(service, task_id)
    invoker.run(cmd)
    return '', 204

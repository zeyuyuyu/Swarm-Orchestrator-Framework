import os
import time
import random
import logging
from typing import List, Tuple
from collections import defaultdict

logger = logging.getLogger(__name__)

class TaskScheduler:
    def __init__(self, worker_nodes: List[str], task_queue: List[dict]):
        self.worker_nodes = worker_nodes
        self.task_queue = task_queue
        self.node_resources = defaultdict(lambda: {'cpu': 0, 'memory': 0, 'gpu': 0})
        self.task_assignments = defaultdict(list)

    def schedule_tasks(self):
        while self.task_queue:
            task = self.task_queue.pop(0)
            best_node, best_score = self.find_best_node(task)
            if best_node:
                self.assign_task(task, best_node)
            else:
                self.task_queue.append(task)
                time.sleep(1)

    def find_best_node(self, task: dict) -> Tuple[str, float]:
        best_node = None
        best_score = float('-inf')
        for node in self.worker_nodes:
            score = self.score_node(node, task)
            if score > best_score:
                best_node = node
                best_score = score
        return best_node, best_score

    def score_node(self, node: str, task: dict) -> float:
        node_resources = self.node_resources[node]
        score = 0
        if node_resources['cpu'] >= task['cpu']:
            score += 1
        if node_resources['memory'] >= task['memory']:
            score += 1
        if node_resources['gpu'] >= task['gpu']:
            score += 1
        return score

    def assign_task(self, task: dict, node: str):
        self.task_assignments[node].append(task)
        self.update_node_resources(node, task)

    def update_node_resources(self, node: str, task: dict):
        self.node_resources[node]['cpu'] -= task['cpu']
        self.node_resources[node]['memory'] -= task['memory']
        self.node_resources[node]['gpu'] -= task['gpu']

def main():
    worker_nodes = ['node1', 'node2', 'node3', 'node4', 'node5']
    task_queue = [
        {'name': 'task1', 'cpu': 2, 'memory': 4, 'gpu': 1},
        {'name': 'task2', 'cpu': 4, 'memory': 8, 'gpu': 0},
        {'name': 'task3', 'cpu': 1, 'memory': 2, 'gpu': 2},
        {'name': 'task4', 'cpu': 3, 'memory': 6, 'gpu': 1},
        {'name': 'task5', 'cpu': 2, 'memory': 4, 'gpu': 0},
    ]

    scheduler = TaskScheduler(worker_nodes, task_queue)
    scheduler.schedule_tasks()

    for node, tasks in scheduler.task_assignments.items():
        print(f'Node {node}: {[t["name"] for t in tasks]}')

if __name__ == '__main__':
    main()
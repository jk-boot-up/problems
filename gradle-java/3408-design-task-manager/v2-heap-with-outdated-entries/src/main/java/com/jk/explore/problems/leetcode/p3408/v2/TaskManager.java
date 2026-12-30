package com.jk.explore.problems.leetcode.p3408.v2;

import java.util.List;
import java.util.PriorityQueue;

public class TaskManager {

    private final MyHashMap<Integer, int[]> tasks = new MyHashMap<>(); // taskId -> user, priority
    private final PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(b[1], a[1])); // priority, taskId

    public TaskManager(List<List<Integer>> tasks) {
        for (List<Integer> t : tasks) add(t.get(0), t.get(1), t.get(2));
    }

    public void add(int userId, int taskId, int priority) {
        tasks.put(taskId, new int[]{userId, priority});
        heap.add(new int[]{priority, taskId});
    }

    public void edit(int taskId, int newPriority) {
        add(tasks.get(taskId)[0], taskId, newPriority);
    }

    public void rmv(int taskId) {
        tasks.remove(taskId);
    }

    public int execTop() {
        while (!heap.isEmpty()) {
            int[] top = heap.poll(), task = tasks.get(top[1]);
            if (task == null || task[1] != top[0]) continue;
            tasks.remove(top[1]);
            return task[0];
        }
        return -1;
    }
}

package com.jk.explore.problems.leetcode.p3408.v1;

import java.util.List;
import java.util.TreeSet;

public class TaskManager {

    private final MyHashMap<Integer, int[]> tasks = new MyHashMap<>(); // taskId -> priority, taskId, user
    private final TreeSet<int[]> order = new TreeSet<>((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));

    public TaskManager(List<List<Integer>> tasks) {
        for (List<Integer> t : tasks) add(t.get(0), t.get(1), t.get(2));
    }

    public void add(int userId, int taskId, int priority) {
        int[] task = {priority, taskId, userId};
        tasks.put(taskId, task);
        order.add(task);
    }

    public void edit(int taskId, int newPriority) {
        int user = tasks.get(taskId)[2];
        rmv(taskId);
        add(user, taskId, newPriority);
    }

    public void rmv(int taskId) {
        order.remove(tasks.get(taskId));
        tasks.remove(taskId);
    }

    public int execTop() {
        if (order.isEmpty()) return -1;
        int[] top = order.last();
        rmv(top[1]);
        return top[2];
    }
}

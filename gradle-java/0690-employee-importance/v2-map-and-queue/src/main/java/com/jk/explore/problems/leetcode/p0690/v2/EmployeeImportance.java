package com.jk.explore.problems.leetcode.p0690.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class EmployeeImportance {

    static class Employee {
        public int id, importance;
        public List<Integer> subordinates;

        Employee(int id, int importance, List<Integer> subordinates) {
            this.id = id;
            this.importance = importance;
            this.subordinates = subordinates;
        }
    }

    public int getImportance(List<Employee> employees, int id) {
        MyHashMap<Integer, Employee> byId = new MyHashMap<>();
        for (Employee e : employees) byId.put(e.id, e);
        Deque<Integer> queue = new ArrayDeque<>(List.of(id));
        int total = 0;
        while (!queue.isEmpty()) {
            Employee e = byId.get(queue.poll());
            total += e.importance;
            queue.addAll(e.subordinates);
        }
        return total;
    }
}

package com.jk.explore.problems.leetcode.p0690.v1;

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
        int total = 0;
        for (Employee e : employees) {
            if (e.id != id) continue;
            total = e.importance;
            for (int below : e.subordinates) total += getImportance(employees, below);
        }
        return total;
    }
}

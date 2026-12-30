package com.jk.explore.problems.leetcode.p1700.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class StudentsUnableToEat {

    public int countStudents(int[] students, int[] sandwiches) {
        Deque<Integer> queue = new ArrayDeque<>();
        for (int s : students) queue.add(s);
        int top = 0, refused = 0;
        while (refused < queue.size()) {
            int student = queue.poll();
            if (student == sandwiches[top]) {
                top++;
                refused = 0;
            } else {
                queue.add(student);
                refused++;
            }
        }
        return queue.size();
    }
}

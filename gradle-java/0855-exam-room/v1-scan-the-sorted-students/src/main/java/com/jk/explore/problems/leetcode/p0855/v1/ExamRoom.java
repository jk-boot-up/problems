package com.jk.explore.problems.leetcode.p0855.v1;

import java.util.ArrayList;
import java.util.List;

public class ExamRoom {

    private final int n;
    private final List<Integer> students = new ArrayList<>();

    public ExamRoom(int n) {
        this.n = n;
    }

    public int seat() {
        if (students.isEmpty()) {
            students.add(0);
            return 0;
        }
        int best = students.getFirst(), seat = 0, at = 0;
        for (int i = 1; i < students.size(); i++) {
            int d = (students.get(i) - students.get(i - 1)) / 2;
            if (d > best) {
                best = d;
                seat = students.get(i - 1) + d;
                at = i;
            }
        }
        if (n - 1 - students.getLast() > best) {
            seat = n - 1;
            at = students.size();
        }
        students.add(at, seat);
        return seat;
    }

    public void leave(int p) {
        students.remove((Integer) p);
    }
}

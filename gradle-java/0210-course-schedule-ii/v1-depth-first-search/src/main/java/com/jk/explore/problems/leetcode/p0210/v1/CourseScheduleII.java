package com.jk.explore.problems.leetcode.p0210.v1;

import java.util.ArrayList;
import java.util.List;

public class CourseScheduleII {

    private List<List<Integer>> needs;
    private int[] state; // 0 = new, 1 = in progress, 2 = done
    private int[] order;
    private int taken;

    public int[] findOrder(int numCourses, int[][] prerequisites) {
        needs = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) needs.add(new ArrayList<>());
        for (int[] p : prerequisites) needs.get(p[0]).add(p[1]);
        state = new int[numCourses];
        order = new int[numCourses];
        taken = 0;
        for (int c = 0; c < numCourses; c++) if (!finish(c)) return new int[0];
        return order;
    }

    private boolean finish(int course) {
        if (state[course] > 0) return state[course] == 2;
        state[course] = 1;
        for (int need : needs.get(course)) if (!finish(need)) return false;
        state[course] = 2;
        order[taken++] = course;
        return true;
    }
}

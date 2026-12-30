package com.jk.explore.problems.leetcode.p1462.v1;

import java.util.ArrayList;
import java.util.List;

public class CourseScheduleIV {

    public List<Boolean> checkIfPrerequisite(int numCourses, int[][] prerequisites, int[][] queries) {
        List<List<Integer>> later = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) later.add(new ArrayList<>());
        for (int[] p : prerequisites) later.get(p[0]).add(p[1]);
        List<Boolean> out = new ArrayList<>();
        for (int[] q : queries) out.add(reaches(later, q[0], q[1], new boolean[numCourses]));
        return out;
    }

    private boolean reaches(List<List<Integer>> later, int from, int to, boolean[] seen) {
        if (from == to) return true;
        seen[from] = true;
        for (int next : later.get(from)) if (!seen[next] && reaches(later, next, to, seen)) return true;
        return false;
    }
}

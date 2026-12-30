package com.jk.explore.problems.leetcode.p0630.v1;

import java.util.Arrays;
import java.util.Comparator;

public class CourseSchedule {

    public int scheduleCourse(int[][] courses) {
        int[][] byDeadline = courses.clone();
        Arrays.sort(byDeadline, Comparator.comparingInt(c -> c[1]));
        int[] finish = new int[courses.length + 1];
        int most = 0;
        for (int[] c : byDeadline) {
            for (int k = most; k >= 0; k--) {
                int end = finish[k] + c[0];
                if (end > c[1]) continue;
                if (k == most) finish[++most] = end;
                else finish[k + 1] = Math.min(finish[k + 1], end);
            }
        }
        return most;
    }
}

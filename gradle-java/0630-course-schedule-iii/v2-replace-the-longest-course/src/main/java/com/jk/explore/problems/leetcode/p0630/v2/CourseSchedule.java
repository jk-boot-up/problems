package com.jk.explore.problems.leetcode.p0630.v2;

import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

public class CourseSchedule {

    public int scheduleCourse(int[][] courses) {
        int[][] byDeadline = courses.clone();
        Arrays.sort(byDeadline, Comparator.comparingInt(c -> c[1]));
        PriorityQueue<Integer> taken = new PriorityQueue<>(Comparator.reverseOrder());
        int time = 0;
        for (int[] c : byDeadline) {
            taken.add(c[0]);
            time += c[0];
            if (time > c[1]) time -= taken.poll();
        }
        return taken.size();
    }
}

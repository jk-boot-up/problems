package com.jk.explore.problems.leetcode.p1094.v2;

import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

public class CarPooling {

    public boolean carPooling(int[][] trips, int capacity) {
        int[][] sorted = trips.clone();
        Arrays.sort(sorted, Comparator.comparingInt(t -> t[1]));
        PriorityQueue<int[]> running = new PriorityQueue<>(Comparator.comparingInt(t -> t[2]));
        int passengers = 0;
        for (int[] trip : sorted) {
            while (!running.isEmpty() && running.peek()[2] <= trip[1]) passengers -= running.poll()[0];
            passengers += trip[0];
            if (passengers > capacity) return false;
            running.add(trip);
        }
        return true;
    }
}

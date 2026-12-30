package com.jk.explore.problems.leetcode.p1834.v2;

import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

public class SingleThreadedCpu {

    public int[] getOrder(int[][] tasks) {
        int n = tasks.length, next = 0;
        Integer[] byArrival = new Integer[n];
        for (int i = 0; i < n; i++) byArrival[i] = i;
        Arrays.sort(byArrival, Comparator.comparingInt(i -> tasks[i][0]));
        PriorityQueue<Integer> ready = new PriorityQueue<>((a, b) -> tasks[a][1] != tasks[b][1] ? Integer.compare(tasks[a][1], tasks[b][1]) : Integer.compare(a, b));
        int[] order = new int[n];
        long time = 0;
        for (int done = 0; done < n; ) {
            while (next < n && tasks[byArrival[next]][0] <= time) ready.add(byArrival[next++]);
            if (ready.isEmpty()) {
                time = tasks[byArrival[next]][0];
                continue;
            }
            int task = ready.poll();
            order[done++] = task;
            time += tasks[task][1];
        }
        return order;
    }
}

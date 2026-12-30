package com.jk.explore.problems.leetcode.p1383.v2;

import java.util.Arrays;
import java.util.PriorityQueue;

public class MaxTeamPerformance {

    public int maxPerformance(int n, int[] speed, int[] efficiency, int k) {
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(efficiency[b], efficiency[a]));
        PriorityQueue<Integer> team = new PriorityQueue<>();
        long sum = 0, best = 0;
        for (int i : order) {
            team.add(speed[i]);
            sum += speed[i];
            if (team.size() > k) sum -= team.poll();
            best = Math.max(best, sum * efficiency[i]);
        }
        return (int) (best % 1_000_000_007);
    }
}

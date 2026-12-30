package com.jk.explore.problems.leetcode.p0857.v2;

import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

public class MinCostToHireWorkers {

    public double mincostToHireWorkers(int[] quality, int[] wage, int k) {
        Integer[] order = new Integer[quality.length];
        for (int i = 0; i < order.length; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingDouble(i -> (double) wage[i] / quality[i]));
        PriorityQueue<Integer> largest = new PriorityQueue<>(Comparator.reverseOrder());
        double best = Double.MAX_VALUE;
        int sum = 0;
        for (int i : order) {
            largest.add(quality[i]);
            sum += quality[i];
            if (largest.size() > k) sum -= largest.poll();
            if (largest.size() == k) best = Math.min(best, sum * ((double) wage[i] / quality[i]));
        }
        return best;
    }
}

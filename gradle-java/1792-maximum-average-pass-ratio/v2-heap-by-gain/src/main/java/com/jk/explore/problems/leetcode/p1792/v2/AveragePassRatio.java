package com.jk.explore.problems.leetcode.p1792.v2;

import java.util.PriorityQueue;

public class AveragePassRatio {

    public double maxAverageRatio(int[][] classes, int extraStudents) {
        PriorityQueue<double[]> heap = new PriorityQueue<>((a, b) -> Double.compare(b[0], a[0])); // gain, pass, total
        for (int[] c : classes) heap.add(entry(c[0], c[1]));
        while (extraStudents-- > 0) {
            double[] best = heap.poll();
            heap.add(entry(best[1] + 1, best[2] + 1));
        }
        double sum = 0;
        for (double[] c : heap) sum += c[1] / c[2];
        return sum / classes.length;
    }

    private double[] entry(double pass, double total) {
        return new double[]{(pass + 1) / (total + 1) - pass / total, pass, total};
    }
}

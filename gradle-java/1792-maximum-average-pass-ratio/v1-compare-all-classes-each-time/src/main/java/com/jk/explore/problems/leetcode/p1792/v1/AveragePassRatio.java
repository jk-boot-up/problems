package com.jk.explore.problems.leetcode.p1792.v1;

import java.util.*;

public class AveragePassRatio {

    public double maxAverageRatio(int[][] classes, int extraStudents) {
        int n = classes.length;
        double[] pass = new double[n], total = new double[n];
        for (int i = 0; i < n; i++) {
            pass[i] = classes[i][0];
            total[i] = classes[i][1];
        }
        while (extraStudents-- > 0) {
            int best = 0;
            double most = -1;
            for (int i = 0; i < n; i++) {
                double gain = (pass[i] + 1) / (total[i] + 1) - pass[i] / total[i];
                if (gain > most) {
                    most = gain;
                    best = i;
                }
            }
            pass[best]++;
            total[best]++;
        }
        double sum = 0;
        for (int i = 0; i < n; i++) sum += pass[i] / total[i];
        return sum / n;
    }
}

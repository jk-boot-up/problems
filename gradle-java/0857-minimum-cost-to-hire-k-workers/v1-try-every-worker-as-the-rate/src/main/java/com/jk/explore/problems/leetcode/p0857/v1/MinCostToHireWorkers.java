package com.jk.explore.problems.leetcode.p0857.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class MinCostToHireWorkers {

    public double mincostToHireWorkers(int[] quality, int[] wage, int k) {
        double best = Double.MAX_VALUE;
        for (int i = 0; i < quality.length; i++) {
            List<Integer> available = new ArrayList<>();
            for (int j = 0; j < quality.length; j++)
                if ((long) wage[j] * quality[i] <= (long) wage[i] * quality[j]) available.add(quality[j]);
            if (available.size() < k) continue;
            Collections.sort(available);
            int sum = 0;
            for (int j = 0; j < k; j++) sum += available.get(j);
            best = Math.min(best, (double) sum * wage[i] / quality[i]);
        }
        return best;
    }
}

package com.jk.explore.problems.leetcode.p2462.v1;

import java.util.ArrayList;
import java.util.List;

public class TotalCostToHire {

    public long totalCost(int[] costs, int k, int candidates) {
        List<Integer> workers = new ArrayList<>();
        for (int cost : costs) workers.add(cost);
        long total = 0;
        while (k-- > 0) {
            int best = 0;
            for (int i = 1; i < workers.size(); i++) {
                boolean candidate = i < candidates || i >= workers.size() - candidates;
                if (candidate && workers.get(i) < workers.get(best)) best = i;
            }
            total += workers.remove(best);
        }
        return total;
    }
}

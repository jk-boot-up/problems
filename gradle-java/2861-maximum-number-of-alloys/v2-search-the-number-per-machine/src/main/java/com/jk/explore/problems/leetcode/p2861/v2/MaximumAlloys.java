package com.jk.explore.problems.leetcode.p2861.v2;

import java.util.List;

public class MaximumAlloys {

    public int maxNumberOfAlloys(int n, int k, int budget, List<List<Integer>> composition, List<Integer> stock, List<Integer> cost) {
        int best = 0;
        for (List<Integer> machine : composition) {
            int lo = best, hi = stock.getFirst() + budget;
            while (lo < hi) {
                int alloys = lo + (hi - lo + 1) / 2;
                long price = 0;
                for (int j = 0; j < n && price <= budget; j++)
                    price += Math.max(0, (long) alloys * machine.get(j) - stock.get(j)) * cost.get(j);
                if (price <= budget) lo = alloys;
                else hi = alloys - 1;
            }
            best = lo;
        }
        return best;
    }
}

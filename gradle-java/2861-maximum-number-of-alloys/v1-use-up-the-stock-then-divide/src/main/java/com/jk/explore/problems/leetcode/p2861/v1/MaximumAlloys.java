package com.jk.explore.problems.leetcode.p2861.v1;

import java.util.Arrays;
import java.util.Comparator;
import java.util.List;

public class MaximumAlloys {

    public int maxNumberOfAlloys(int n, int k, int budget, List<List<Integer>> composition, List<Integer> stock, List<Integer> cost) {
        int best = 0;
        for (List<Integer> need : composition) {
            Integer[] order = new Integer[n];
            for (int j = 0; j < n; j++) order[j] = j;
            Arrays.sort(order, Comparator.comparingInt(j -> stock.get(j) / need.get(j)));
            long rate = 0, fixed = 0; // price for x alloys: rate * x - fixed
            long reachable = 0;
            for (int i = 0; i < n; i++) {
                int j = order[i];
                rate += (long) need.get(j) * cost.get(j);
                fixed += (long) stock.get(j) * cost.get(j);
                long x = (budget + fixed) / rate, runsOut = i + 1 < n ? stock.get(order[i + 1]) / need.get(order[i + 1]) : Long.MAX_VALUE;
                reachable = Math.max(stock.get(j) / need.get(j), Math.min(x, runsOut));
                if (x <= runsOut) break;
            }
            best = (int) Math.max(best, reachable);
        }
        return best;
    }
}

package com.jk.explore.problems.leetcode.p2866.v1;

import java.util.List;

public class BeautifulTowers {

    public long maximumSumOfHeights(List<Integer> maxHeights) {
        int n = maxHeights.size();
        long best = 0;
        for (int peak = 0; peak < n; peak++) {
            long sum = maxHeights.get(peak);
            for (int i = peak - 1, h = maxHeights.get(peak); i >= 0; i--) sum += h = Math.min(h, maxHeights.get(i));
            for (int i = peak + 1, h = maxHeights.get(peak); i < n; i++) sum += h = Math.min(h, maxHeights.get(i));
            best = Math.max(best, sum);
        }
        return best;
    }
}

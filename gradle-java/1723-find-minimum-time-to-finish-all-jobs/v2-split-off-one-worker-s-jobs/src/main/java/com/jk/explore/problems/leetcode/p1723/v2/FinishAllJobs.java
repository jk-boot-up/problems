package com.jk.explore.problems.leetcode.p1723.v2;

import java.util.*;

public class FinishAllJobs {

    public int minimumTimeRequired(int[] jobs, int k) {
        int all = 1 << jobs.length;
        int[] sum = new int[all];
        for (int mask = 1; mask < all; mask++) {
            int low = Integer.numberOfTrailingZeros(mask);
            sum[mask] = sum[mask & mask - 1] + jobs[low];
        }
        int[] time = sum.clone(); // one worker does everything
        for (int worker = 2; worker <= k; worker++) {
            for (int mask = all - 1; mask > 0; mask--)
                for (int mine = mask; mine > 0; mine = mine - 1 & mask) time[mask] = Math.min(time[mask], Math.max(sum[mine], time[mask ^ mine]));
        }
        return time[all - 1];
    }
}

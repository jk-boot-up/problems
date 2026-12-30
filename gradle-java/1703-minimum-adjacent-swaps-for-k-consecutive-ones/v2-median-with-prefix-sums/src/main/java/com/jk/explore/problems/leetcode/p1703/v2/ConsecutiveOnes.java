package com.jk.explore.problems.leetcode.p1703.v2;

import java.util.ArrayList;
import java.util.List;

public class ConsecutiveOnes {

    public int minMoves(int[] nums, int k) {
        List<Integer> q = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) if (nums[i] == 1) q.add(i - q.size());
        long[] sum = new long[q.size() + 1];
        for (int i = 0; i < q.size(); i++) sum[i + 1] = sum[i] + q.get(i);
        int left = k / 2, right = k - 1 - left;
        long best = Long.MAX_VALUE;
        for (int i = 0; i + k <= q.size(); i++) {
            int mid = i + left;
            long cost = (sum[i + k] - sum[mid + 1]) - (sum[mid] - sum[i]) + (long) (left - right) * q.get(mid);
            best = Math.min(best, cost);
        }
        return (int) best;
    }
}

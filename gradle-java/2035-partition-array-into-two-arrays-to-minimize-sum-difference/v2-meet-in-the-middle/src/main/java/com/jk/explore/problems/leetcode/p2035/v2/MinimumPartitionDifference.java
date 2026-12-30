package com.jk.explore.problems.leetcode.p2035.v2;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class MinimumPartitionDifference {

    public int minimumDifference(int[] nums) {
        int n = nums.length / 2, total = 0;
        for (int x : nums) total += x;
        List<List<Integer>> left = sums(nums, 0, n), right = sums(nums, n, n);
        int best = Integer.MAX_VALUE;
        for (int k = 0; k <= n; k++) {
            List<Integer> a = left.get(k), b = right.get(n - k);
            Collections.sort(a);
            Collections.sort(b);
            for (int i = 0, j = b.size() - 1; i < a.size() && j >= 0; ) {
                int diff = 2 * (a.get(i) + b.get(j)) - total;
                best = Math.min(best, Math.abs(diff));
                if (diff < 0) i++;
                else j--;
            }
        }
        return best;
    }

    private List<List<Integer>> sums(int[] nums, int from, int n) {
        List<List<Integer>> bySize = new ArrayList<>();
        for (int k = 0; k <= n; k++) bySize.add(new ArrayList<>());
        int[] sum = new int[1 << n];
        bySize.getFirst().add(0);
        for (int mask = 1; mask < 1 << n; mask++) {
            sum[mask] = sum[mask & (mask - 1)] + nums[from + Integer.numberOfTrailingZeros(mask)];
            bySize.get(Integer.bitCount(mask)).add(sum[mask]);
        }
        return bySize;
    }
}

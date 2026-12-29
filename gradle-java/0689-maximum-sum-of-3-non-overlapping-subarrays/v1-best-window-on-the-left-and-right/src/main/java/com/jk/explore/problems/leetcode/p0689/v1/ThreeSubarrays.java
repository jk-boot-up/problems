package com.jk.explore.problems.leetcode.p0689.v1;

import java.util.*;

public class ThreeSubarrays {

    public int[] maxSumOfThreeSubarrays(int[] nums, int k) {
        int w = nums.length - k + 1, sum = 0;
        int[] sums = new int[w], left = new int[w], right = new int[w];
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            if (i >= k) sum -= nums[i - k];
            if (i >= k - 1) sums[i - k + 1] = sum;
        }
        for (int i = 1; i < w; i++) left[i] = sums[i] > sums[left[i - 1]] ? i : left[i - 1];
        right[w - 1] = w - 1;
        for (int i = w - 2; i >= 0; i--) right[i] = sums[i] >= sums[right[i + 1]] ? i : right[i + 1];
        int[] best = null;
        int most = 0;
        for (int m = k; m + k < w; m++) {
            int l = left[m - k], r = right[m + k], total = sums[l] + sums[m] + sums[r];
            if (total <= most) continue;
            most = total;
            best = new int[]{l, m, r};
        }
        return best;
    }
}

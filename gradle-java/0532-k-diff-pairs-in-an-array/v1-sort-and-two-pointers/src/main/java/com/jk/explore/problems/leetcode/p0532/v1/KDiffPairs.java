package com.jk.explore.problems.leetcode.p0532.v1;

import java.util.Arrays;

public class KDiffPairs {

    public int findPairs(int[] nums, int k) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int pairs = 0;
        for (int l = 0, r = 1; r < a.length; ) {
            if (l == r || a[r] - a[l] < k) r++;
            else if (a[r] - a[l] > k) l++;
            else {
                pairs++;
                do l++; while (l < a.length && a[l] == a[l - 1]);
                r = Math.max(r, l);
            }
        }
        return pairs;
    }
}

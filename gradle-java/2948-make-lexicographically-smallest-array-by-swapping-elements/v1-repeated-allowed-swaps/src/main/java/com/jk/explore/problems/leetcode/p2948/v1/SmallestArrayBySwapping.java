package com.jk.explore.problems.leetcode.p2948.v1;

import java.util.*;

public class SmallestArrayBySwapping {

    public int[] lexicographicallySmallestArray(int[] nums, int limit) {
        int[] a = nums.clone();
        for (boolean changed = true; changed; ) {
            changed = false;
            for (int i = 0; i < a.length; i++) {
                for (int j = i + 1; j < a.length; j++) {
                    if (a[i] <= a[j] || a[i] - a[j] > limit) continue;
                    int t = a[i];
                    a[i] = a[j];
                    a[j] = t;
                    changed = true;
                }
            }
        }
        return a;
    }
}

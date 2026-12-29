package com.jk.explore.problems.leetcode.p3191.v1;

import java.util.*;

public class FlipThreeToOnes {

    public int minOperations(int[] nums) {
        int[] a = nums.clone();
        int operations = 0, n = a.length;
        for (int i = 0; i + 2 < n; i++) {
            if (a[i] == 1) continue;
            for (int j = i; j < i + 3; j++) a[j] ^= 1;
            operations++;
        }
        return a[n - 2] == 1 && a[n - 1] == 1 ? operations : -1;
    }
}

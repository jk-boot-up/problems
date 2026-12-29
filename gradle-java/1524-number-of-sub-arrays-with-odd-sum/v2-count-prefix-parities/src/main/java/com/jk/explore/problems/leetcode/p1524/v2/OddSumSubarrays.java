package com.jk.explore.problems.leetcode.p1524.v2;

import java.util.*;

public class OddSumSubarrays {

    public int numOfSubarrays(int[] arr) {
        long total = 0;
        int[] seen = {1, 0};
        int parity = 0;
        for (int x : arr) {
            parity = (parity + x) % 2;
            total += seen[1 - parity];
            seen[parity]++;
        }
        return (int) (total % 1_000_000_007);
    }
}

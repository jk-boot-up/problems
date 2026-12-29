package com.jk.explore.problems.leetcode.p1524.v1;

import java.util.*;

public class OddSumSubarrays {

    public int numOfSubarrays(int[] arr) {
        long total = 0;
        for (int i = 0; i < arr.length; i++) {
            int parity = 0;
            for (int j = i; j < arr.length; j++) {
                parity = (parity + arr[j]) % 2;
                total += parity;
            }
        }
        return (int) (total % 1_000_000_007);
    }
}

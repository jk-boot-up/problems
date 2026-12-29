package com.jk.explore.problems.leetcode.p0923.v1;

import java.util.*;

public class ThreeSumMultiplicity {

    public int threeSumMulti(int[] arr, int target) {
        long[] pairs = new long[201];
        long total = 0;
        for (int k = 0; k < arr.length; k++) {
            int missing = target - arr[k];
            if (missing >= 0 && missing <= 200) total += pairs[missing];
            for (int i = 0; i < k; i++) pairs[arr[i] + arr[k]]++;
        }
        return (int) (total % 1_000_000_007);
    }
}

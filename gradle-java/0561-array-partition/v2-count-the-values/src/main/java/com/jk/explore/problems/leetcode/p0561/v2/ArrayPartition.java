package com.jk.explore.problems.leetcode.p0561.v2;

import java.util.*;

public class ArrayPartition {

    public int arrayPairSum(int[] nums) {
        int[] count = new int[20_001];
        for (int x : nums) count[x + 10_000]++;
        int sum = 0;
        boolean first = true;
        for (int i = 0; i < count.length; i++) {
            for (int k = count[i]; k > 0; k--) {
                if (first) sum += i - 10_000;
                first = !first;
            }
        }
        return sum;
    }
}

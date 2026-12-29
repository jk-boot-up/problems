package com.jk.explore.problems.leetcode.p1399.v1;

import java.util.*;

public class LargestDigitSumGroups {

    public int countLargestGroup(int n) {
        int[] size = new int[9 * String.valueOf(n).length() + 1];
        int max = 0, groups = 0;
        for (int i = 1; i <= n; i++) {
            int sum = 0;
            for (int x = i; x > 0; x /= 10) sum += x % 10;
            max = Math.max(max, ++size[sum]);
        }
        for (int s : size) if (s == max) groups++;
        return groups;
    }
}

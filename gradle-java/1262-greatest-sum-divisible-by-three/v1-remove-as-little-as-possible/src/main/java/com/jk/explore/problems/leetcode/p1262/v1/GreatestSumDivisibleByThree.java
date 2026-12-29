package com.jk.explore.problems.leetcode.p1262.v1;

import java.util.*;

public class GreatestSumDivisibleByThree {

    public int maxSumDivThree(int[] nums) {
        int none = 100_000, sum = 0;
        int[][] small = {{none, none}, {none, none}, {none, none}};
        for (int x : nums) {
            sum += x;
            int[] s = small[x % 3];
            if (x < s[0]) {
                s[1] = s[0];
                s[0] = x;
            } else if (x < s[1]) s[1] = x;
        }
        int r = sum % 3;
        if (r == 0) return sum;
        return Math.max(0, sum - Math.min(small[r][0], small[3 - r][0] + small[3 - r][1]));
    }
}

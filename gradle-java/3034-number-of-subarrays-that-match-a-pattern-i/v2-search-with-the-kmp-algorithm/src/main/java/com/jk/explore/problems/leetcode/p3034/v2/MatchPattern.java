package com.jk.explore.problems.leetcode.p3034.v2;

import java.util.*;

public class MatchPattern {

    public int countMatchingSubarrays(int[] nums, int[] pattern) {
        int m = pattern.length, count = 0;
        int[] border = new int[m];
        for (int i = 1, k = 0; i < m; i++) {
            while (k > 0 && pattern[i] != pattern[k]) k = border[k - 1];
            if (pattern[i] == pattern[k]) k++;
            border[i] = k;
        }
        for (int i = 1, k = 0; i < nums.length; i++) {
            int sign = Integer.compare(nums[i], nums[i - 1]);
            while (k > 0 && (k == m || sign != pattern[k])) k = border[k - 1];
            if (sign == pattern[k]) k++;
            if (k == m) count++;
        }
        return count;
    }
}

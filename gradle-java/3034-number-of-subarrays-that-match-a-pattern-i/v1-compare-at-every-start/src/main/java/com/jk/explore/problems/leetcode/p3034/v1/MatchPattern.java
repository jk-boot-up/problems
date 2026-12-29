package com.jk.explore.problems.leetcode.p3034.v1;

import java.util.*;

public class MatchPattern {

    public int countMatchingSubarrays(int[] nums, int[] pattern) {
        int count = 0;
        for (int i = 0; i + pattern.length < nums.length; i++) {
            int k = 0;
            while (k < pattern.length && Integer.compare(nums[i + k + 1], nums[i + k]) == pattern[k]) k++;
            if (k == pattern.length) count++;
        }
        return count;
    }
}

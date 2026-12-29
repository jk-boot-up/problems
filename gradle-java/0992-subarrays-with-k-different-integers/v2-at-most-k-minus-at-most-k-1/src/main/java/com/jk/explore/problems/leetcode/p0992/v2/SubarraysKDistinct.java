package com.jk.explore.problems.leetcode.p0992.v2;

import java.util.*;

public class SubarraysKDistinct {

    public int subarraysWithKDistinct(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }

    private int atMost(int[] nums, int k) {
        int[] count = new int[nums.length + 1];
        int left = 0, distinct = 0, total = 0;
        for (int right = 0; right < nums.length; right++) {
            if (count[nums[right]]++ == 0) distinct++;
            while (distinct > k) if (--count[nums[left++]] == 0) distinct--;
            total += right - left + 1;
        }
        return total;
    }
}

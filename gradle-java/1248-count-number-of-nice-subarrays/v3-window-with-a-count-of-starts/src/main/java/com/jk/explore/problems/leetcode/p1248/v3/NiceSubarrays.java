package com.jk.explore.problems.leetcode.p1248.v3;

import java.util.*;

public class NiceSubarrays {

    public int numberOfSubarrays(int[] nums, int k) {
        int left = 0, odd = 0, starts = 0, total = 0;
        for (int x : nums) {
            if (x % 2 == 1) {
                odd++;
                starts = 0;
            }
            while (odd == k) {
                starts++;
                if (nums[left++] % 2 == 1) odd--;
            }
            total += starts;
        }
        return total;
    }
}

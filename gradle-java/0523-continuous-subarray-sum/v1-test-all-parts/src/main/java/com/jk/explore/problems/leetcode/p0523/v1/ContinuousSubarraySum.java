package com.jk.explore.problems.leetcode.p0523.v1;

import java.util.*;

public class ContinuousSubarraySum {

    public boolean checkSubarraySum(int[] nums, int k) {
        for (int start = 0; start < nums.length; start++) {
            int rest = nums[start] % k;
            for (int end = start + 1; end < nums.length; end++) {
                rest = (rest + nums[end] % k) % k;
                if (rest == 0) return true;
            }
        }
        return false;
    }
}

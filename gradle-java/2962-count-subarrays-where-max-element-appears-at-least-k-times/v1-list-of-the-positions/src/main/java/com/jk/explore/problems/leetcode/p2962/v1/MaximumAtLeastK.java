package com.jk.explore.problems.leetcode.p2962.v1;

import java.util.ArrayList;
import java.util.List;

public class MaximumAtLeastK {

    public long countSubarrays(int[] nums, int k) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        List<Integer> positions = new ArrayList<>();
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] == max) positions.add(i);
            if (positions.size() >= k) total += positions.get(positions.size() - k) + 1;
        }
        return total;
    }
}

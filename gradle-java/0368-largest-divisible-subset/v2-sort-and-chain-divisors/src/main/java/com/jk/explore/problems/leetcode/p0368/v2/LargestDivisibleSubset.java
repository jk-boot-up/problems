package com.jk.explore.problems.leetcode.p0368.v2;

import java.util.Arrays;
import java.util.LinkedList;
import java.util.List;

public class LargestDivisibleSubset {

    public List<Integer> largestDivisibleSubset(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length, last = 0;
        int[] size = new int[n], before = new int[n];
        for (int i = 0; i < n; i++) {
            before[i] = -1;
            for (int j = 0; j < i; j++) {
                if (nums[i] % nums[j] != 0 || size[j] + 1 <= size[i]) continue;
                size[i] = size[j] + 1;
                before[i] = j;
            }
            if (size[i] > size[last]) last = i;
        }
        LinkedList<Integer> out = new LinkedList<>();
        for (int i = last; i >= 0; i = before[i]) out.addFirst(nums[i]);
        return out;
    }
}

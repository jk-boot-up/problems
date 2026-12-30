package com.jk.explore.problems.leetcode.p0368.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class LargestDivisibleSubset {

    private List<Integer> best;

    public List<Integer> largestDivisibleSubset(int[] nums) {
        Arrays.sort(nums);
        best = List.of();
        choose(nums, 0, new ArrayList<>());
        return best;
    }

    private void choose(int[] nums, int i, List<Integer> chain) {
        if (chain.size() > best.size()) best = new ArrayList<>(chain);
        if (i == nums.length || chain.size() + nums.length - i <= best.size()) return;
        if (chain.isEmpty() || nums[i] % chain.getLast() == 0) {
            chain.add(nums[i]);
            choose(nums, i + 1, chain);
            chain.removeLast();
        }
        choose(nums, i + 1, chain);
    }
}

package com.jk.explore.problems.leetcode.p0039.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class CombinationSum {

    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        int[] sorted = candidates.clone();
        Arrays.sort(sorted);
        List<List<List<Integer>>> ways = new ArrayList<>();
        for (int s = 0; s <= target; s++) ways.add(new ArrayList<>());
        ways.get(0).add(List.of());
        for (int candidate : sorted) {
            for (int s = candidate; s <= target; s++) {
                for (List<Integer> smaller : ways.get(s - candidate)) {
                    List<Integer> longer = new ArrayList<>(smaller);
                    longer.add(candidate);
                    ways.get(s).add(longer);
                }
            }
        }
        return ways.get(target);
    }
}

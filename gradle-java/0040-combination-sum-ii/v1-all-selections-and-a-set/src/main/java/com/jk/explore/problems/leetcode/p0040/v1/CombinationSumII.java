package com.jk.explore.problems.leetcode.p0040.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class CombinationSumII {

    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        int[] sorted = candidates.clone();
        Arrays.sort(sorted);
        List<List<Integer>> out = new ArrayList<>();
        choose(sorted, 0, target, new ArrayList<>(), new MyHashSet<>(), out);
        return out;
    }

    private void choose(int[] a, int i, int left, List<Integer> chosen, MyHashSet<List<Integer>> seen, List<List<Integer>> out) {
        if (left == 0) {
            List<Integer> copy = new ArrayList<>(chosen);
            if (seen.add(copy)) out.add(copy);
            return;
        }
        if (i == a.length || left < 0) return;
        chosen.add(a[i]);
        choose(a, i + 1, left - a[i], chosen, seen, out);
        chosen.removeLast();
        choose(a, i + 1, left, chosen, seen, out);
    }
}

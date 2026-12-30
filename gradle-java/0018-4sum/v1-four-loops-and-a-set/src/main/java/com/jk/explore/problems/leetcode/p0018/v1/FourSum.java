package com.jk.explore.problems.leetcode.p0018.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class FourSum {

    public List<List<Integer>> fourSum(int[] nums, int target) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int n = a.length;
        MyHashSet<List<Integer>> seen = new MyHashSet<>();
        List<List<Integer>> out = new ArrayList<>();
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                for (int k = j + 1; k < n; k++)
                    for (int l = k + 1; l < n; l++) {
                        if ((long) a[i] + a[j] + a[k] + a[l] != target) continue;
                        List<Integer> four = List.of(a[i], a[j], a[k], a[l]);
                        if (seen.add(four)) out.add(four);
                    }
        return out;
    }
}

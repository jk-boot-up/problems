package com.jk.explore.problems.leetcode.p3488.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class ClosestEqualElement {

    public List<Integer> solveQueries(int[] nums, int[] queries) {
        int n = nums.length;
        int[] distance = new int[n];
        Arrays.fill(distance, n);
        MyHashMap<Integer, Integer> last = new MyHashMap<>();
        for (int i = 0; i < 2 * n; i++) {
            Integer before = last.put(nums[i % n], i);
            if (before == null) continue;
            distance[i % n] = Math.min(distance[i % n], i - before);
            distance[before % n] = Math.min(distance[before % n], i - before);
        }
        List<Integer> out = new ArrayList<>();
        for (int q : queries) out.add(distance[q] == n ? -1 : distance[q]);
        return out;
    }
}

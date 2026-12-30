package com.jk.explore.problems.leetcode.p3507.v2;

import java.util.PriorityQueue;

public class PairRemoval {

    public int minimumPairRemoval(int[] nums) {
        int n = nums.length, falls = 0, operations = 0;
        long[] value = new long[n];
        int[] before = new int[n], after = new int[n];
        boolean[] gone = new boolean[n];
        PriorityQueue<long[]> pairs = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Long.compare(a[0], b[0]) : Long.compare(a[1], b[1]));
        for (int i = 0; i < n; i++) {
            value[i] = nums[i];
            before[i] = i - 1;
            after[i] = i + 1;
            if (i + 1 < n) pairs.add(new long[]{(long) nums[i] + nums[i + 1], i});
            if (i + 1 < n && nums[i] > nums[i + 1]) falls++;
        }
        while (falls > 0) {
            long[] pair = pairs.poll();
            int i = (int) pair[1], j = after[i];
            if (gone[i] || j == n || value[i] + value[j] != pair[0]) continue; // outdated
            int left = before[i], right = after[j];
            if (left >= 0 && value[left] > value[i]) falls--;
            if (value[i] > value[j]) falls--;
            if (right < n && value[j] > value[right]) falls--;
            value[i] = pair[0];
            gone[j] = true;
            after[i] = right;
            if (right < n) before[right] = i;
            operations++;
            if (left >= 0) {
                if (value[left] > value[i]) falls++;
                pairs.add(new long[]{value[left] + value[i], left});
            }
            if (right < n) {
                if (value[i] > value[right]) falls++;
                pairs.add(new long[]{value[i] + value[right], i});
            }
        }
        return operations;
    }
}

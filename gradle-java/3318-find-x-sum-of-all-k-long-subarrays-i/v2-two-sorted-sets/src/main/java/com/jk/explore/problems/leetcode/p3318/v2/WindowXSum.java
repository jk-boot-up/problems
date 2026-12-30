package com.jk.explore.problems.leetcode.p3318.v2;

import java.util.Comparator;
import java.util.TreeSet;

public class WindowXSum {

    private static final Comparator<int[]> ORDER = (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]);
    private TreeSet<int[]> top, rest; // {count, value}
    private int sum, x;

    public int[] findXSum(int[] nums, int k, int x) {
        this.x = x;
        top = new TreeSet<>(ORDER);
        rest = new TreeSet<>(ORDER);
        sum = 0;
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        int[] out = new int[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            change(count, nums[i], 1);
            if (i >= k) change(count, nums[i - k], -1);
            if (i >= k - 1) out[i - k + 1] = sum;
        }
        return out;
    }

    private void change(MyHashMap<Integer, Integer> count, int value, int by) {
        int old = count.getOrDefault(value, 0);
        int[] pair = {old, value};
        if (top.remove(pair)) sum -= old * value;
        else rest.remove(pair);
        count.put(value, old + by);
        if (old + by > 0) rest.add(new int[]{old + by, value});
        if (top.size() < x && !rest.isEmpty()) raise();
        if (!rest.isEmpty() && ORDER.compare(rest.last(), top.first()) > 0) {
            int[] weakest = top.pollFirst();
            sum -= weakest[0] * weakest[1];
            raise();
            rest.add(weakest);
        }
    }

    private void raise() {
        int[] best = rest.pollLast();
        sum += best[0] * best[1];
        top.add(best);
    }
}

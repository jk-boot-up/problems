package com.jk.explore.problems.leetcode.p0668.v1;

import java.util.Comparator;
import java.util.PriorityQueue;

public class MultiplicationTable {

    public int findKthNumber(int m, int n, int k) {
        PriorityQueue<int[]> next = new PriorityQueue<>(Comparator.comparingInt(e -> e[0])); // value, row
        for (int i = 1; i <= m; i++) next.add(new int[]{i, i});
        int value = 0;
        while (k-- > 0) {
            int[] e = next.poll();
            value = e[0];
            e[0] += e[1];
            if (e[0] <= e[1] * n) next.add(e);
        }
        return value;
    }
}

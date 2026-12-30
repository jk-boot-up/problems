package com.jk.explore.problems.leetcode.p2561.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class RearrangingFruits {

    public long minCost(int[] basket1, int[] basket2) {
        int[] a = basket1.clone(), b = basket2.clone();
        Arrays.sort(a);
        Arrays.sort(b);
        List<Integer> fromA = new ArrayList<>(), fromB = new ArrayList<>();
        int n = a.length, i = 0, j = 0;
        while (i < n || j < n) {
            if (i < n && j < n && a[i] == b[j]) {
                i++;
                j++;
            } else if (j == n || i < n && a[i] < b[j]) {
                if (i + 1 == n || a[i + 1] != a[i]) return -1;
                fromA.add(a[i]);
                i += 2;
            } else {
                if (j + 1 == n || b[j + 1] != b[j]) return -1;
                fromB.add(b[j]);
                j += 2;
            }
        }
        long cost = 0;
        int cheapest = Math.min(a[0], b[0]), m = fromA.size();
        for (int k = 0; k < m; k++) cost += Math.min(2 * cheapest, Math.min(fromA.get(k), fromB.get(m - 1 - k)));
        return cost;
    }
}

package com.jk.explore.problems.leetcode.p2127.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class MaximumInvitations {

    public int maximumInvitations(int[] favorite) {
        int n = favorite.length;
        int[] fans = new int[n], chain = new int[n];
        for (int f : favorite) fans[f]++;
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (fans[i] == 0) queue.add(i);
        while (!queue.isEmpty()) {
            int i = queue.poll(), f = favorite[i];
            fans[i] = -1; // not on a cycle
            chain[f] = Math.max(chain[f], chain[i] + 1);
            if (--fans[f] == 0) queue.add(f);
        }
        int longest = 0, pairs = 0;
        for (int i = 0; i < n; i++) {
            int length = 0;
            for (int j = i; fans[j] > 0; j = favorite[j]) {
                fans[j] = -1;
                length++;
            }
            if (length == 2) pairs += 2 + chain[i] + chain[favorite[i]];
            else longest = Math.max(longest, length);
        }
        return Math.max(longest, pairs);
    }
}

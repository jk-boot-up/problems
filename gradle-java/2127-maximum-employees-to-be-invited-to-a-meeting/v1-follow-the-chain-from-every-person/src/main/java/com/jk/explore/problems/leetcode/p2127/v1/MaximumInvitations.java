package com.jk.explore.problems.leetcode.p2127.v1;

import java.util.*;

public class MaximumInvitations {

    public int maximumInvitations(int[] favorite) {
        int n = favorite.length, longest = 0, pairs = 0;
        int[] chain = new int[n], seenBy = new int[n];
        for (int start = 0; start < n; start++) {
            int at = start, steps = 0;
            while (seenBy[at] != start + 1 && favorite[favorite[at]] != at) {
                seenBy[at] = start + 1;
                at = favorite[at];
                steps++;
            }
            if (favorite[favorite[at]] == at) chain[at] = Math.max(chain[at], steps + 1);
            else if (at == start) longest = Math.max(longest, steps);
        }
        for (int length : chain) pairs += length;
        return Math.max(longest, pairs);
    }
}

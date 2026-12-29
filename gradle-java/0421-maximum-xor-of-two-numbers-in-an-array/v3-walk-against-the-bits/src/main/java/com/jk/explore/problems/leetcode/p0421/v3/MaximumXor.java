package com.jk.explore.problems.leetcode.p0421.v3;

import java.util.*;

public class MaximumXor {

    public int findMaximumXOR(int[] nums) {
        int[][] child = new int[31 * nums.length + 1][2];
        int size = 1, best = 0;
        for (int x : nums) {
            int node = 0;
            for (int b = 30; b >= 0; b--) {
                int bit = x >> b & 1;
                if (child[node][bit] == 0) child[node][bit] = size++;
                node = child[node][bit];
            }
            int partner = 0, xor = 0;
            for (int b = 30; b >= 0; b--) {
                int wanted = 1 - (x >> b & 1);
                if (child[partner][wanted] != 0) {
                    xor |= 1 << b;
                    partner = child[partner][wanted];
                } else partner = child[partner][1 - wanted];
            }
            best = Math.max(best, xor);
        }
        return best;
    }
}

package com.jk.explore.problems.leetcode.p0421.v2;

import java.util.*;

public class MaximumXor {

    public int findMaximumXOR(int[] nums) {
        int best = 0;
        for (int b = 30; b >= 0; b--) {
            int candidate = best >> b | 1; // best has zeros from bit b on
            MyHashSet<Integer> prefixes = new MyHashSet<>();
            for (int x : nums) {
                prefixes.add(x >> b);
                if (!prefixes.contains(x >> b ^ candidate)) continue;
                best |= 1 << b;
                break;
            }
        }
        return best;
    }
}

package com.jk.explore.problems.leetcode.p3445.v1;

import java.util.*;

public class FrequencyDifference {

    public int maxDifference(String s, int k) {
        int best = Integer.MIN_VALUE;
        for (int i = 0; i < s.length(); i++) {
            int[] count = new int[5];
            for (int j = i; j < s.length(); j++) {
                count[s.charAt(j) - '0']++;
                if (j - i + 1 < k) continue;
                int odd = 0, even = Integer.MAX_VALUE;
                for (int c : count) {
                    if (c % 2 == 1) odd = Math.max(odd, c);
                    else if (c > 0) even = Math.min(even, c);
                }
                if (odd > 0 && even < Integer.MAX_VALUE) best = Math.max(best, odd - even);
            }
        }
        return best;
    }
}

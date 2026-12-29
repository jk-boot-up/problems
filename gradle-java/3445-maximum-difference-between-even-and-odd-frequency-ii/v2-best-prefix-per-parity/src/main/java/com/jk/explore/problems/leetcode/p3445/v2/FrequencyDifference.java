package com.jk.explore.problems.leetcode.p3445.v2;

import java.util.*;

public class FrequencyDifference {

    public int maxDifference(String s, int k) {
        int best = Integer.MIN_VALUE;
        for (char a = '0'; a <= '4'; a++)
            for (char b = '0'; b <= '4'; b++) if (a != b) best = Math.max(best, difference(s, k, a, b));
        return best;
    }

    private int difference(String s, int k, char a, char b) {
        int none = Integer.MAX_VALUE / 2, best = Integer.MIN_VALUE;
        int[] min = {none, none, none, none};
        int endA = 0, endB = 0, startA = 0, startB = 0;
        for (int end = 1, start = 0; end <= s.length(); end++) {
            if (s.charAt(end - 1) == a) endA++;
            if (s.charAt(end - 1) == b) endB++;
            while (end - start >= k && endB > startB) {
                int parity = startA % 2 * 2 + startB % 2;
                min[parity] = Math.min(min[parity], startA - startB);
                if (s.charAt(start) == a) startA++;
                if (s.charAt(start) == b) startB++;
                start++;
            }
            int fitting = min[(endA + 1) % 2 * 2 + endB % 2];
            if (fitting != none) best = Math.max(best, endA - endB - fitting);
        }
        return best;
    }
}

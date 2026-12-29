package com.jk.explore.problems.leetcode.p1358.v1;

import java.util.*;

public class SubstringsWithAllThree {

    public int numberOfSubstrings(String s) {
        int n = s.length(), count = 0;
        for (int i = 0; i < n; i++) {
            int seen = 0;
            for (int j = i; j < n; j++) {
                seen |= 1 << s.charAt(j) - 'a';
                if (seen < 7) continue;
                count += n - j;
                break;
            }
        }
        return count;
    }
}

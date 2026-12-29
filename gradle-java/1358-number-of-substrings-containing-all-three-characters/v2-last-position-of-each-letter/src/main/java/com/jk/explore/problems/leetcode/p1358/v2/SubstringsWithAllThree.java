package com.jk.explore.problems.leetcode.p1358.v2;

import java.util.*;

public class SubstringsWithAllThree {

    public int numberOfSubstrings(String s) {
        int[] last = {-1, -1, -1};
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            last[s.charAt(i) - 'a'] = i;
            count += 1 + Math.min(last[0], Math.min(last[1], last[2]));
        }
        return count;
    }
}

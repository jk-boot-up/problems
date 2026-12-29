package com.jk.explore.problems.leetcode.p2269.v1;

import java.util.*;

public class KBeauty {

    public int divisorSubstrings(int num, int k) {
        String s = String.valueOf(num);
        int beauty = 0;
        for (int i = 0; i + k <= s.length(); i++) {
            long part = Long.parseLong(s.substring(i, i + k));
            if (part != 0 && num % part == 0) beauty++;
        }
        return beauty;
    }
}

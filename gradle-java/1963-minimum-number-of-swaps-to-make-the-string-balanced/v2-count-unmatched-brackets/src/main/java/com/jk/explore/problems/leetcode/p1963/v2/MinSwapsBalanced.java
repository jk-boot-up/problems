package com.jk.explore.problems.leetcode.p1963.v2;

import java.util.*;

public class MinSwapsBalanced {

    public int minSwaps(String s) {
        int open = 0, unmatched = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '[') open++;
            else if (open > 0) open--;
            else unmatched++;
        }
        return (unmatched + 1) / 2;
    }
}

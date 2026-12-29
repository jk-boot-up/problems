package com.jk.explore.problems.leetcode.p1051.v2;

import java.util.*;

public class HeightChecker {

    public int heightChecker(int[] heights) {
        int[] count = new int[101];
        for (int h : heights) count[h]++;
        int wrong = 0, expected = 0;
        for (int h : heights) {
            while (count[expected] == 0) expected++;
            if (h != expected) wrong++;
            count[expected]--;
        }
        return wrong;
    }
}

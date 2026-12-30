package com.jk.explore.problems.leetcode.p1051.v1;

import java.util.Arrays;

public class HeightChecker {

    public int heightChecker(int[] heights) {
        int[] expected = heights.clone();
        Arrays.sort(expected);
        int wrong = 0;
        for (int i = 0; i < heights.length; i++) if (heights[i] != expected[i]) wrong++;
        return wrong;
    }
}

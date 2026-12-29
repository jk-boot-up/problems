package com.jk.explore.problems.leetcode.p0836.v1;

import java.util.*;

public class RectangleOverlap {

    public boolean isRectangleOverlap(int[] rec1, int[] rec2) {
        int left = Math.max(rec1[0], rec2[0]), right = Math.min(rec1[2], rec2[2]);
        int bottom = Math.max(rec1[1], rec2[1]), top = Math.min(rec1[3], rec2[3]);
        return left < right && bottom < top;
    }
}

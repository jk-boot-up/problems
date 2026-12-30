package com.jk.explore.problems.leetcode.p0223.v1;

import java.util.Arrays;

public class RectangleArea {

    public int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        int[] xs = {ax1, ax2, bx1, bx2}, ys = {ay1, ay2, by1, by2};
        Arrays.sort(xs);
        Arrays.sort(ys);
        int area = 0;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                boolean inA = ax1 <= xs[i] && xs[i] < ax2 && ay1 <= ys[j] && ys[j] < ay2;
                boolean inB = bx1 <= xs[i] && xs[i] < bx2 && by1 <= ys[j] && ys[j] < by2;
                if (inA || inB) area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]);
            }
        }
        return area;
    }
}

package com.jk.explore.problems.leetcode.p0832.v2;

import java.util.*;

public class FlipImage {

    public int[][] flipAndInvertImage(int[][] image) {
        for (int[] row : image) {
            for (int l = 0, r = row.length - 1; l <= r; l++, r--) {
                int left = row[l];
                row[l] = row[r] ^ 1;
                row[r] = left ^ 1;
            }
        }
        return image;
    }
}

package com.jk.explore.problems.leetcode.p0546.v1;

import java.util.*;

public class RemoveBoxes {

    public int removeBoxes(int[] boxes) {
        int best = 0;
        for (int i = 0, j; i < boxes.length; i = j) {
            j = i;
            while (j < boxes.length && boxes[j] == boxes[i]) j++;
            int[] rest = new int[boxes.length - (j - i)];
            System.arraycopy(boxes, 0, rest, 0, i);
            System.arraycopy(boxes, j, rest, i, boxes.length - j);
            best = Math.max(best, (j - i) * (j - i) + removeBoxes(rest));
        }
        return best;
    }
}

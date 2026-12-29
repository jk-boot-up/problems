package com.jk.explore.problems.leetcode.p2381.v2;

import java.util.*;

public class ShiftingLetters {

    public String shiftingLetters(String s, int[][] shifts) {
        int[] change = new int[s.length() + 1];
        for (int[] q : shifts) {
            int by = q[2] == 1 ? 1 : -1;
            change[q[0]] += by;
            change[q[1] + 1] -= by;
        }
        char[] out = s.toCharArray();
        int shift = 0;
        for (int i = 0; i < out.length; i++) {
            shift += change[i];
            out[i] = (char) ('a' + Math.floorMod(out[i] - 'a' + shift, 26));
        }
        return new String(out);
    }
}

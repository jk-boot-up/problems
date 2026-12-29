package com.jk.explore.problems.leetcode.p2381.v1;

import java.util.*;

public class ShiftingLetters {

    public String shiftingLetters(String s, int[][] shifts) {
        char[] a = s.toCharArray();
        for (int[] q : shifts) {
            for (int i = q[0]; i <= q[1]; i++) {
                if (q[2] == 1) a[i] = a[i] == 'z' ? 'a' : (char) (a[i] + 1);
                else a[i] = a[i] == 'a' ? 'z' : (char) (a[i] - 1);
            }
        }
        return new String(a);
    }
}

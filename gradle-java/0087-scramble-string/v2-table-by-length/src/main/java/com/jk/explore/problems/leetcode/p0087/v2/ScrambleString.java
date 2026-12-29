package com.jk.explore.problems.leetcode.p0087.v2;

import java.util.*;

public class ScrambleString {

    public boolean isScramble(String s1, String s2) {
        int n = s1.length();
        boolean[][][] ok = new boolean[n + 1][n][n];
        for (int length = 1; length <= n; length++) {
            for (int i = 0; i + length <= n; i++) {
                for (int j = 0; j + length <= n; j++) {
                    boolean fits = length == 1 && s1.charAt(i) == s2.charAt(j);
                    for (int k = 1; k < length && !fits; k++)
                        fits = ok[k][i][j] && ok[length - k][i + k][j + k]
                                || ok[k][i][j + length - k] && ok[length - k][i + k][j];
                    ok[length][i][j] = fits;
                }
            }
        }
        return ok[n][0][0];
    }
}

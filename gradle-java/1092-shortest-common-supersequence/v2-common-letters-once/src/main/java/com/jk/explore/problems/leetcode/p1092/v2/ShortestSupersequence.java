package com.jk.explore.problems.leetcode.p1092.v2;

import java.util.*;

public class ShortestSupersequence {

    public String shortestCommonSupersequence(String str1, String str2) {
        int i = str1.length(), j = str2.length();
        int[][] lcs = new int[i + 1][j + 1];
        for (int a = 1; a <= i; a++)
            for (int b = 1; b <= j; b++)
                lcs[a][b] = str1.charAt(a - 1) == str2.charAt(b - 1) ? lcs[a - 1][b - 1] + 1 : Math.max(lcs[a - 1][b], lcs[a][b - 1]);
        StringBuilder out = new StringBuilder();
        while (i > 0 && j > 0) {
            if (str1.charAt(i - 1) == str2.charAt(j - 1)) {
                out.append(str1.charAt(--i));
                j--;
            } else if (lcs[i - 1][j] >= lcs[i][j - 1]) out.append(str1.charAt(--i));
            else out.append(str2.charAt(--j));
        }
        return str1.substring(0, i) + str2.substring(0, j) + out.reverse();
    }
}

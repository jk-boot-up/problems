package com.jk.explore.problems.leetcode.p1092.v1;

import java.util.*;

public class ShortestSupersequence {

    public String shortestCommonSupersequence(String str1, String str2) {
        int m = str2.length();
        String[] above = new String[m + 1];
        for (int j = 0; j <= m; j++) above[j] = str2.substring(0, j);
        for (int i = 1; i <= str1.length(); i++) {
            String[] row = new String[m + 1];
            row[0] = str1.substring(0, i);
            for (int j = 1; j <= m; j++) {
                char a = str1.charAt(i - 1), b = str2.charAt(j - 1);
                if (a == b) row[j] = above[j - 1] + a;
                else row[j] = above[j].length() <= row[j - 1].length() ? above[j] + a : row[j - 1] + b;
            }
            above = row;
        }
        return above[m];
    }
}

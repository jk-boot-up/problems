package com.jk.explore.problems.leetcode.p1657.v1;

import java.util.*;

public class CloseStrings {

    public boolean closeStrings(String word1, String word2) {
        int[] a = new int[26], b = new int[26];
        for (char c : word1.toCharArray()) a[c - 'a']++;
        for (char c : word2.toCharArray()) b[c - 'a']++;
        for (int i = 0; i < 26; i++) if (a[i] == 0 != (b[i] == 0)) return false;
        for (int count : a) {
            int j = 0;
            while (j < 26 && b[j] != count) j++;
            if (j == 26) return false;
            b[j] = -1;
        }
        return true;
    }
}

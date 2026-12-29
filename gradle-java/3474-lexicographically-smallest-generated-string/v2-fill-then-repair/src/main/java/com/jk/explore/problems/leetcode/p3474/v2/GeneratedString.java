package com.jk.explore.problems.leetcode.p3474.v2;

import java.util.*;

public class GeneratedString {

    public String generateString(String str1, String str2) {
        int n = str1.length(), m = str2.length();
        char[] word = new char[n + m - 1];
        for (int i = 0; i < n; i++) {
            if (str1.charAt(i) == 'F') continue;
            for (int j = 0; j < m; j++) {
                if (word[i + j] != 0 && word[i + j] != str2.charAt(j)) return "";
                word[i + j] = str2.charAt(j);
            }
        }
        boolean[] free = new boolean[word.length];
        for (int i = 0; i < word.length; i++) {
            free[i] = word[i] == 0;
            if (free[i]) word[i] = 'a';
        }
        for (int i = 0; i < n; i++) {
            if (str1.charAt(i) == 'T' || !new String(word, i, m).equals(str2)) continue;
            int j = i + m - 1;
            while (j >= i && !free[j]) j--;
            if (j < i) return "";
            word[j] = 'b';
            free[j] = false;
        }
        return new String(word);
    }
}

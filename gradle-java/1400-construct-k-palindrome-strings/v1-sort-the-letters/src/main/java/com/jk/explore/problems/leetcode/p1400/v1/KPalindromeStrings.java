package com.jk.explore.problems.leetcode.p1400.v1;

import java.util.Arrays;

public class KPalindromeStrings {

    public boolean canConstruct(String s, int k) {
        char[] letters = s.toCharArray();
        Arrays.sort(letters);
        int odd = 0;
        for (int i = 0, j = 0; i < letters.length; i = j) {
            while (j < letters.length && letters[j] == letters[i]) j++;
            odd += (j - i) % 2;
        }
        return odd <= k && k <= letters.length;
    }
}

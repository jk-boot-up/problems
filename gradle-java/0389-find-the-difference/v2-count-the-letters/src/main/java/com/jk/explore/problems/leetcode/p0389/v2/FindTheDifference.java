package com.jk.explore.problems.leetcode.p0389.v2;

public class FindTheDifference {

    public char findTheDifference(String s, String t) {
        int[] count = new int[26];
        for (char c : t.toCharArray()) count[c - 'a']++;
        for (char c : s.toCharArray()) count[c - 'a']--;
        char c = 'a';
        while (count[c - 'a'] == 0) c++;
        return c;
    }
}

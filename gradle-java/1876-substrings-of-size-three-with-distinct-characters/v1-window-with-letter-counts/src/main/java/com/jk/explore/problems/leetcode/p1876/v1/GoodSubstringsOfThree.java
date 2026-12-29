package com.jk.explore.problems.leetcode.p1876.v1;

import java.util.*;

public class GoodSubstringsOfThree {

    public int countGoodSubstrings(String s) {
        int size = 3, different = 0, good = 0;
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) {
            if (count[s.charAt(i) - 'a']++ == 0) different++;
            if (i >= size && --count[s.charAt(i - size) - 'a'] == 0) different--;
            if (different == size) good++;
        }
        return good;
    }
}

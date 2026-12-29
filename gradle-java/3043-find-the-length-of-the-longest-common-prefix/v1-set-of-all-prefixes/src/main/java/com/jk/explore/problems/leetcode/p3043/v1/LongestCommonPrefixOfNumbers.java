package com.jk.explore.problems.leetcode.p3043.v1;

import java.util.*;

public class LongestCommonPrefixOfNumbers {

    public int longestCommonPrefix(int[] arr1, int[] arr2) {
        MyHashSet<Integer> prefixes = new MyHashSet<>();
        for (int x : arr1) for (; x > 0; x /= 10) prefixes.add(x);
        int longest = 0;
        for (int y : arr2) {
            while (y > longest && !prefixes.contains(y)) y /= 10;
            longest = Math.max(longest, y > 0 && prefixes.contains(y) ? y : 0);
        }
        return longest == 0 ? 0 : String.valueOf(longest).length();
    }
}

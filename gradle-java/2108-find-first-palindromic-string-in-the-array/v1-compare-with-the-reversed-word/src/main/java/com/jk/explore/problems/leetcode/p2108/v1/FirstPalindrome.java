package com.jk.explore.problems.leetcode.p2108.v1;

public class FirstPalindrome {

    public String firstPalindrome(String[] words) {
        for (String word : words) if (new StringBuilder(word).reverse().toString().equals(word)) return word;
        return "";
    }
}

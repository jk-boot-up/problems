package com.jk.explore.problems.leetcode.p0557.v1;

import java.util.StringJoiner;

public class ReverseWordsIII {

    public String reverseWords(String s) {
        StringJoiner out = new StringJoiner(" ");
        for (String word : s.split(" ")) out.add(new StringBuilder(word).reverse());
        return out.toString();
    }
}

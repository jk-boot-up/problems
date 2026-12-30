package com.jk.explore.problems.leetcode.p0290.v1;

import java.util.List;

public class WordPattern {

    public boolean wordPattern(String pattern, String s) {
        List<String> words = List.of(s.split(" "));
        if (words.size() != pattern.length()) return false;
        for (int i = 0; i < words.size(); i++)
            if (pattern.indexOf(pattern.charAt(i)) != words.indexOf(words.get(i))) return false;
        return true;
    }
}

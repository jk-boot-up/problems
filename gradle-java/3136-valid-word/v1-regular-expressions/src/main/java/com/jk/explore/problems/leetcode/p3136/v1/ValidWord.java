package com.jk.explore.problems.leetcode.p3136.v1;

public class ValidWord {

    public boolean isValid(String word) {
        return word.matches("[a-zA-Z0-9]{3,}")
                && word.matches(".*[aeiouAEIOU].*")
                && word.matches(".*[a-zA-Z&&[^aeiouAEIOU]].*");
    }
}

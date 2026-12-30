package com.jk.explore.problems.leetcode.p0412.v2;

import java.util.ArrayList;
import java.util.List;

public class FizzBuzz {

    private static final int[] DIVISORS = {3, 5};
    private static final String[] WORDS = {"Fizz", "Buzz"};

    public List<String> fizzBuzz(int n) {
        List<String> out = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            StringBuilder text = new StringBuilder();
            for (int k = 0; k < DIVISORS.length; k++) if (i % DIVISORS[k] == 0) text.append(WORDS[k]);
            out.add(text.isEmpty() ? String.valueOf(i) : text.toString());
        }
        return out;
    }
}

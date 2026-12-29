package com.jk.explore.problems.leetcode.p1092.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestSupersequenceTest {

    private final ShortestSupersequence solution = new ShortestSupersequence();

    private void check(int length, String a, String b) {
        String s = solution.shortestCommonSupersequence(a, b);
        assertEquals(length, s.length());
        assertTrue(contains(s, a) && contains(s, b));
    }

    private boolean contains(String s, String part) {
        int i = 0;
        for (char c : s.toCharArray()) if (i < part.length() && part.charAt(i) == c) i++;
        return i == part.length();
    }

    @Test
    void examples() {
        check(5, "abac", "cab");
        check(8, "aaaaaaaa", "aaaaaaaa");
        check(6, "abc", "xyz");
        check(7, "banana", "ananas");
    }
}

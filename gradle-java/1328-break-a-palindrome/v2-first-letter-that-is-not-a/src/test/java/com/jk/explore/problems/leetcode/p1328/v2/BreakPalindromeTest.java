package com.jk.explore.problems.leetcode.p1328.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BreakPalindromeTest {

    private final BreakPalindrome solution = new BreakPalindrome();

    @Test
    void examples() {
        assertEquals("aaccba", solution.breakPalindrome("abccba"));
        assertEquals("", solution.breakPalindrome("a"));
        assertEquals("ab", solution.breakPalindrome("aa"));
        assertEquals("abb", solution.breakPalindrome("aba"));
    }
}

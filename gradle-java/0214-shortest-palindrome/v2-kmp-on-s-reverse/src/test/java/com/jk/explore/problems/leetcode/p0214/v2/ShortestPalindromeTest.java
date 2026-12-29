package com.jk.explore.problems.leetcode.p0214.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestPalindromeTest {

    private final ShortestPalindrome solution = new ShortestPalindrome();

    @Test
    void examples() {
        assertEquals("aaacecaaa", solution.shortestPalindrome("aacecaaa"));
        assertEquals("dcbabcd", solution.shortestPalindrome("abcd"));
        assertEquals("", solution.shortestPalindrome(""));
        assertEquals("aba", solution.shortestPalindrome("aba"));
        assertEquals("aaa", solution.shortestPalindrome("aaa"));
    }
}

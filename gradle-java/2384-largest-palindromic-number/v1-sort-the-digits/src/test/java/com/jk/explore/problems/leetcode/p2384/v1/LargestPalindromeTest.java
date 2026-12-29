package com.jk.explore.problems.leetcode.p2384.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestPalindromeTest {

    private final LargestPalindrome solution = new LargestPalindrome();

    @Test
    void examples() {
        assertEquals("7449447", solution.largestPalindromic("444947137"));
        assertEquals("9", solution.largestPalindromic("00009"));
        assertEquals("0", solution.largestPalindromic("0000"));
        assertEquals("1001", solution.largestPalindromic("0011"));
        assertEquals("0", solution.largestPalindromic("0"));
    }
}

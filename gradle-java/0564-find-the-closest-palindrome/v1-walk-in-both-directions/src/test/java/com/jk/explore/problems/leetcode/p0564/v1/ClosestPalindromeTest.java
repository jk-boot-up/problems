package com.jk.explore.problems.leetcode.p0564.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ClosestPalindromeTest {

    private final ClosestPalindrome solution = new ClosestPalindrome();

    @Test
    void examples() {
        assertEquals("121", solution.nearestPalindromic("123"));
        assertEquals("0", solution.nearestPalindromic("1"));
        assertEquals("9", solution.nearestPalindromic("10"));
        assertEquals("9", solution.nearestPalindromic("11"));
        assertEquals("101", solution.nearestPalindromic("99"));
        assertEquals("999", solution.nearestPalindromic("1000"));
        assertEquals("1001", solution.nearestPalindromic("999"));
        assertEquals("88", solution.nearestPalindromic("89"));
        assertEquals("12344321", solution.nearestPalindromic("12345678"));
    }
}

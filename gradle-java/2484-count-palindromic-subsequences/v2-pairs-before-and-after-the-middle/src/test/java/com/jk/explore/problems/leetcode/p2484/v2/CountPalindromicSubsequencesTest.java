package com.jk.explore.problems.leetcode.p2484.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountPalindromicSubsequencesTest {

    private final CountPalindromicSubsequences solution = new CountPalindromicSubsequences();

    @Test
    void examples() {
        assertEquals(2, solution.countPalindromes("103301"));
        assertEquals(21, solution.countPalindromes("0000000"));
        assertEquals(2, solution.countPalindromes("9999900000"));
        assertEquals(0, solution.countPalindromes("1234"));
        assertEquals(1, solution.countPalindromes("12321"));
    }
}

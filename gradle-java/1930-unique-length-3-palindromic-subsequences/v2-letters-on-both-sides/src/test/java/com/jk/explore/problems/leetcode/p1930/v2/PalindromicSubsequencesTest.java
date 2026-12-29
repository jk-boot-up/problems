package com.jk.explore.problems.leetcode.p1930.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PalindromicSubsequencesTest {

    private final PalindromicSubsequences solution = new PalindromicSubsequences();

    @Test
    void examples() {
        assertEquals(3, solution.countPalindromicSubsequence("aabca"));
        assertEquals(0, solution.countPalindromicSubsequence("adc"));
        assertEquals(4, solution.countPalindromicSubsequence("bbcbaba"));
        assertEquals(1, solution.countPalindromicSubsequence("aaaa"));
    }
}

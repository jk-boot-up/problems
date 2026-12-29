package com.jk.explore.problems.leetcode.p2472.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class NonOverlappingPalindromesTest {

    private final NonOverlappingPalindromes solution = new NonOverlappingPalindromes();

    @Test
    void examples() {
        assertEquals(2, solution.maxPalindromes("abaccdbbd", 3));
        assertEquals(0, solution.maxPalindromes("adbcda", 2));
        assertEquals(3, solution.maxPalindromes("abc", 1));
        assertEquals(2, solution.maxPalindromes("aaaaa", 2));
    }
}

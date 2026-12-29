package com.jk.explore.problems.leetcode.p1297.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxSubstringOccurrencesTest {

    private final MaxSubstringOccurrences solution = new MaxSubstringOccurrences();

    @Test
    void examples() {
        assertEquals(2, solution.maxFreq("aababcaab", 2, 3, 4));
        assertEquals(2, solution.maxFreq("aaaa", 1, 3, 3));
        assertEquals(3, solution.maxFreq("aabcabcab", 2, 2, 3));
        assertEquals(0, solution.maxFreq("abcde", 2, 3, 3));
    }
}

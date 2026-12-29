package com.jk.explore.problems.leetcode.p2246.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestDifferentPathTest {

    private final LongestDifferentPath solution = new LongestDifferentPath();

    @Test
    void examples() {
        assertEquals(3, solution.longestPath(new int[]{-1, 0, 0, 1, 1, 2}, "abacbe"));
        assertEquals(3, solution.longestPath(new int[]{-1, 0, 0, 0}, "aabc"));
        assertEquals(1, solution.longestPath(new int[]{-1}, "z"));
        assertEquals(1, solution.longestPath(new int[]{-1, 0, 1}, "aaa"));
        assertEquals(5, solution.longestPath(new int[]{-1, 0, 1, 0, 3}, "abcde"));
    }
}

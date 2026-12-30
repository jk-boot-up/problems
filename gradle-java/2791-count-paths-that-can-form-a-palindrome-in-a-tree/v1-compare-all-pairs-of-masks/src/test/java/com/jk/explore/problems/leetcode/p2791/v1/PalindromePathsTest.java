package com.jk.explore.problems.leetcode.p2791.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class PalindromePathsTest {

    private final PalindromePaths solution = new PalindromePaths();

    @Test
    void examples() {
        assertEquals(8L, solution.countPalindromePaths(List.of(-1, 0, 0, 1, 1, 2), "acaabc"));
        assertEquals(10L, solution.countPalindromePaths(List.of(-1, 0, 0, 0, 0), "aaaaa"));
        assertEquals(0L, solution.countPalindromePaths(List.of(-1), "a"));
        assertEquals(2L, solution.countPalindromePaths(List.of(-1, 2, 0), "xba"));
    }
}

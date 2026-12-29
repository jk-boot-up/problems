package com.jk.explore.problems.leetcode.p3043.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestCommonPrefixOfNumbersTest {

    private final LongestCommonPrefixOfNumbers solution = new LongestCommonPrefixOfNumbers();

    @Test
    void examples() {
        assertEquals(3, solution.longestCommonPrefix(new int[]{1, 10, 100}, new int[]{1000}));
        assertEquals(0, solution.longestCommonPrefix(new int[]{1, 2, 3}, new int[]{4, 4, 4}));
        assertEquals(4, solution.longestCommonPrefix(new int[]{5655359, 13}, new int[]{56554, 1}));
    }
}

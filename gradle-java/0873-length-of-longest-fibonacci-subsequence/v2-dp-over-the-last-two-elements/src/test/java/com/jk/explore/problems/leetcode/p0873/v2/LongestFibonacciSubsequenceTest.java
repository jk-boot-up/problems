package com.jk.explore.problems.leetcode.p0873.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestFibonacciSubsequenceTest {

    private final LongestFibonacciSubsequence solution = new LongestFibonacciSubsequence();

    @Test
    void examples() {
        assertEquals(5, solution.lenLongestFibSubseq(new int[]{1, 2, 3, 4, 5, 6, 7, 8}));
        assertEquals(3, solution.lenLongestFibSubseq(new int[]{1, 3, 7, 11, 12, 14, 18}));
        assertEquals(0, solution.lenLongestFibSubseq(new int[]{1, 2, 4}));
    }
}

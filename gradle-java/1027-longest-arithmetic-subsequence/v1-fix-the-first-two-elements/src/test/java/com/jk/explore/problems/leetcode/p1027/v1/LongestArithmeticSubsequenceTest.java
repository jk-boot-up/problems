package com.jk.explore.problems.leetcode.p1027.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestArithmeticSubsequenceTest {

    private final LongestArithmeticSubsequence solution = new LongestArithmeticSubsequence();

    @Test
    void examples() {
        assertEquals(4, solution.longestArithSeqLength(new int[]{3, 6, 9, 12}));
        assertEquals(3, solution.longestArithSeqLength(new int[]{9, 4, 7, 2, 10}));
        assertEquals(4, solution.longestArithSeqLength(new int[]{20, 1, 15, 3, 10, 5, 8}));
        assertEquals(3, solution.longestArithSeqLength(new int[]{5, 5, 5}));
    }
}

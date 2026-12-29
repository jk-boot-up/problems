package com.jk.explore.problems.leetcode.p1727.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestRearrangedSubmatrixTest {

    private final LargestRearrangedSubmatrix solution = new LargestRearrangedSubmatrix();

    @Test
    void examples() {
        assertEquals(4, solution.largestSubmatrix(new int[][]{{0, 0, 1}, {1, 1, 1}, {1, 0, 1}}));
        assertEquals(3, solution.largestSubmatrix(new int[][]{{1, 0, 1, 0, 1}}));
        assertEquals(2, solution.largestSubmatrix(new int[][]{{1, 1, 0}, {1, 0, 1}}));
        assertEquals(0, solution.largestSubmatrix(new int[][]{{0}}));
    }
}

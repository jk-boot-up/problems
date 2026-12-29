package com.jk.explore.problems.leetcode.p0493.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReversePairsTest {

    private final ReversePairs solution = new ReversePairs();

    @Test
    void examples() {
        assertEquals(2, solution.reversePairs(new int[]{1, 3, 2, 3, 1}));
        assertEquals(3, solution.reversePairs(new int[]{2, 4, 3, 5, 1}));
        assertEquals(0, solution.reversePairs(new int[]{2147483647, 2147483647, 2147483647}));
        assertEquals(1, solution.reversePairs(new int[]{-5, -5}));
        assertEquals(0, solution.reversePairs(new int[]{7}));
    }
}

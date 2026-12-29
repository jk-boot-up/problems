package com.jk.explore.problems.leetcode.p0888.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FairCandySwapTest {

    private final FairCandySwap solution = new FairCandySwap();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2}, solution.fairCandySwap(new int[]{1, 1}, new int[]{2, 2}));
        assertArrayEquals(new int[]{1, 2}, solution.fairCandySwap(new int[]{1, 2}, new int[]{2, 3}));
        assertArrayEquals(new int[]{2, 3}, solution.fairCandySwap(new int[]{2}, new int[]{1, 3}));
        assertArrayEquals(new int[]{5, 4}, solution.fairCandySwap(new int[]{1, 2, 5}, new int[]{2, 4}));
    }
}

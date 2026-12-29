package com.jk.explore.problems.leetcode.p0670.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumSwapTest {

    private final MaximumSwap solution = new MaximumSwap();

    @Test
    void examples() {
        assertEquals(7236, solution.maximumSwap(2736));
        assertEquals(9973, solution.maximumSwap(9973));
        assertEquals(9913, solution.maximumSwap(1993));
        assertEquals(98863, solution.maximumSwap(98368));
        assertEquals(0, solution.maximumSwap(0));
    }
}

package com.jk.explore.problems.leetcode.p0907.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SumSubarrayMinsTest {

    private final SumSubarrayMins solution = new SumSubarrayMins();

    @Test
    void examples() {
        assertEquals(17, solution.sumSubarrayMins(new int[]{3, 1, 2, 4}));
        assertEquals(444, solution.sumSubarrayMins(new int[]{11, 81, 94, 43, 3}));
        assertEquals(12, solution.sumSubarrayMins(new int[]{2, 2, 2}));
        assertEquals(5, solution.sumSubarrayMins(new int[]{5}));
    }
}

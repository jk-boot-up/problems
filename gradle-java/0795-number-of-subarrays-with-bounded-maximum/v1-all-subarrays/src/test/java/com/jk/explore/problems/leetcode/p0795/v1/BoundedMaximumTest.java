package com.jk.explore.problems.leetcode.p0795.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BoundedMaximumTest {

    private final BoundedMaximum solution = new BoundedMaximum();

    @Test
    void examples() {
        assertEquals(3, solution.numSubarrayBoundedMax(new int[]{2, 1, 4, 3}, 2, 3));
        assertEquals(7, solution.numSubarrayBoundedMax(new int[]{2, 9, 2, 5, 6}, 2, 8));
        assertEquals(0, solution.numSubarrayBoundedMax(new int[]{1, 1, 9}, 2, 8));
    }
}

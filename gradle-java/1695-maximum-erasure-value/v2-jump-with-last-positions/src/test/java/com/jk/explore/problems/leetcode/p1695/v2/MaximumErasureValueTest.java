package com.jk.explore.problems.leetcode.p1695.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumErasureValueTest {

    private final MaximumErasureValue solution = new MaximumErasureValue();

    @Test
    void examples() {
        assertEquals(17, solution.maximumUniqueSubarray(new int[]{4, 2, 4, 5, 6}));
        assertEquals(8, solution.maximumUniqueSubarray(new int[]{5, 2, 1, 2, 5, 2, 1, 2, 5}));
        assertEquals(7, solution.maximumUniqueSubarray(new int[]{7, 7}));
    }
}

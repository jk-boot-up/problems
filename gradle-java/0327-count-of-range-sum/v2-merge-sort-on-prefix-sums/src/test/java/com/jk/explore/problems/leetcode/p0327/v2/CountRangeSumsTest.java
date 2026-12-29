package com.jk.explore.problems.leetcode.p0327.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountRangeSumsTest {

    private final CountRangeSums solution = new CountRangeSums();

    @Test
    void examples() {
        assertEquals(3, solution.countRangeSum(new int[]{-2, 5, -1}, -2, 2));
        assertEquals(1, solution.countRangeSum(new int[]{0}, 0, 0));
        assertEquals(0, solution.countRangeSum(new int[]{2147483647, 2147483647}, -5, 5));
        assertEquals(6, solution.countRangeSum(new int[]{0, 0, 0}, 0, 0));
    }
}

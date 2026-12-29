package com.jk.explore.problems.leetcode.p1343.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SubarraysAboveAverageTest {

    private final SubarraysAboveAverage solution = new SubarraysAboveAverage();

    @Test
    void examples() {
        assertEquals(3, solution.numOfSubarrays(new int[]{2, 2, 2, 2, 5, 5, 5, 8}, 3, 4));
        assertEquals(6, solution.numOfSubarrays(new int[]{11, 13, 17, 23, 29, 31, 7, 5, 2, 3}, 3, 5));
        assertEquals(1, solution.numOfSubarrays(new int[]{7}, 1, 7));
    }
}

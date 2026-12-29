package com.jk.explore.problems.leetcode.p0719.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class KthSmallestPairDistanceTest {

    private final KthSmallestPairDistance solution = new KthSmallestPairDistance();

    @Test
    void examples() {
        assertEquals(0, solution.smallestDistancePair(new int[]{1, 3, 1}, 1));
        assertEquals(0, solution.smallestDistancePair(new int[]{1, 1, 1}, 2));
        assertEquals(5, solution.smallestDistancePair(new int[]{1, 6, 1}, 3));
        assertEquals(3, solution.smallestDistancePair(new int[]{9, 1, 4, 12, 6}, 4));
    }
}

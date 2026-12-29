package com.jk.explore.problems.leetcode.p0849.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximizeDistanceTest {

    private final MaximizeDistance solution = new MaximizeDistance();

    @Test
    void examples() {
        assertEquals(2, solution.maxDistToClosest(new int[]{1, 0, 0, 0, 1, 0, 1}));
        assertEquals(3, solution.maxDistToClosest(new int[]{1, 0, 0, 0}));
        assertEquals(1, solution.maxDistToClosest(new int[]{0, 1}));
        assertEquals(3, solution.maxDistToClosest(new int[]{0, 0, 0, 1, 0, 0, 1}));
    }
}

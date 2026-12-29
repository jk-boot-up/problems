package com.jk.explore.problems.leetcode.p2035.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumPartitionDifferenceTest {

    private final MinimumPartitionDifference solution = new MinimumPartitionDifference();

    @Test
    void examples() {
        assertEquals(2, solution.minimumDifference(new int[]{3, 9, 7, 3}));
        assertEquals(72, solution.minimumDifference(new int[]{-36, 36}));
        assertEquals(0, solution.minimumDifference(new int[]{2, -1, 0, 4, -2, -9}));
        assertEquals(1, solution.minimumDifference(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
    }
}

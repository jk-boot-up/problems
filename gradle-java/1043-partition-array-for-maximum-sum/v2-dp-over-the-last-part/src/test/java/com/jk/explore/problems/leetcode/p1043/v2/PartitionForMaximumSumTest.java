package com.jk.explore.problems.leetcode.p1043.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PartitionForMaximumSumTest {

    private final PartitionForMaximumSum solution = new PartitionForMaximumSum();

    @Test
    void examples() {
        assertEquals(84, solution.maxSumAfterPartitioning(new int[]{1, 15, 7, 9, 2, 5, 10}, 3));
        assertEquals(83, solution.maxSumAfterPartitioning(new int[]{1, 4, 1, 5, 7, 3, 6, 1, 9, 9, 3}, 4));
        assertEquals(1, solution.maxSumAfterPartitioning(new int[]{1}, 1));
    }
}

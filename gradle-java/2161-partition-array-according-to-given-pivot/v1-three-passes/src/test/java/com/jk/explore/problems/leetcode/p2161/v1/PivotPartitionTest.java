package com.jk.explore.problems.leetcode.p2161.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PivotPartitionTest {

    private final PivotPartition solution = new PivotPartition();

    @Test
    void examples() {
        assertArrayEquals(new int[]{9, 5, 3, 10, 10, 12, 14}, solution.pivotArray(new int[]{9, 12, 5, 10, 14, 3, 10}, 10));
        assertArrayEquals(new int[]{-3, 2, 4, 3}, solution.pivotArray(new int[]{-3, 4, 3, 2}, 2));
        assertArrayEquals(new int[]{7}, solution.pivotArray(new int[]{7}, 7));
    }
}

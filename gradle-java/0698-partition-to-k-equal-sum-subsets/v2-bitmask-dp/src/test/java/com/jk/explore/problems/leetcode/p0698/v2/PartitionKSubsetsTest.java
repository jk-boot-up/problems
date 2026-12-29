package com.jk.explore.problems.leetcode.p0698.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PartitionKSubsetsTest {

    private final PartitionKSubsets solution = new PartitionKSubsets();

    @Test
    void examples() {
        assertTrue(solution.canPartitionKSubsets(new int[]{4, 3, 2, 3, 5, 2, 1}, 4));
        assertFalse(solution.canPartitionKSubsets(new int[]{1, 2, 3, 4}, 3));
        assertTrue(solution.canPartitionKSubsets(new int[]{2, 2, 2, 2}, 2));
        assertFalse(solution.canPartitionKSubsets(new int[]{1, 1, 1, 6}, 3));
        assertTrue(solution.canPartitionKSubsets(new int[]{5}, 1));
    }
}

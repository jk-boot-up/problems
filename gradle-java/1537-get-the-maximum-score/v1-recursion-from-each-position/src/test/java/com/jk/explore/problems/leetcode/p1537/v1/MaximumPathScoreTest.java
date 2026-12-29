package com.jk.explore.problems.leetcode.p1537.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumPathScoreTest {

    private final MaximumPathScore solution = new MaximumPathScore();

    @Test
    void examples() {
        assertEquals(30, solution.maxSum(new int[]{2, 4, 5, 8, 10}, new int[]{4, 6, 8, 9}));
        assertEquals(109, solution.maxSum(new int[]{1, 3, 5, 7, 9}, new int[]{3, 5, 100}));
        assertEquals(40, solution.maxSum(new int[]{1, 2, 3, 4, 5}, new int[]{6, 7, 8, 9, 10}));
    }
}

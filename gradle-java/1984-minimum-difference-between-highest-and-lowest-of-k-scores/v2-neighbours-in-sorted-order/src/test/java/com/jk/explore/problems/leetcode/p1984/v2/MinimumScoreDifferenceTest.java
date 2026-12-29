package com.jk.explore.problems.leetcode.p1984.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumScoreDifferenceTest {

    private final MinimumScoreDifference solution = new MinimumScoreDifference();

    @Test
    void examples() {
        assertEquals(0, solution.minimumDifference(new int[]{90}, 1));
        assertEquals(2, solution.minimumDifference(new int[]{9, 4, 1, 7}, 2));
        assertEquals(5, solution.minimumDifference(new int[]{9, 4, 1, 7}, 3));
    }
}

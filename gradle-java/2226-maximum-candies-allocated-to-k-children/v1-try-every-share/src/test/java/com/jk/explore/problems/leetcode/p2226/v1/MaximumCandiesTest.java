package com.jk.explore.problems.leetcode.p2226.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumCandiesTest {

    private final MaximumCandies solution = new MaximumCandies();

    @Test
    void examples() {
        assertEquals(5, solution.maximumCandies(new int[]{5, 8, 6}, 3));
        assertEquals(0, solution.maximumCandies(new int[]{2, 5}, 11));
        assertEquals(4, solution.maximumCandies(new int[]{9, 9}, 4));
        assertEquals(1, solution.maximumCandies(new int[]{3, 4}, 7));
    }
}

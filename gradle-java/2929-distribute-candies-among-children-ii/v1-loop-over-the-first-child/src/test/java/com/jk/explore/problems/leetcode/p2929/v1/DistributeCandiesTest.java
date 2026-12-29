package com.jk.explore.problems.leetcode.p2929.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DistributeCandiesTest {

    private final DistributeCandies solution = new DistributeCandies();

    @Test
    void examples() {
        assertEquals(3L, solution.distributeCandies(5, 2));
        assertEquals(10L, solution.distributeCandies(3, 3));
        assertEquals(0L, solution.distributeCandies(7, 2));
        assertEquals(500001500001L, solution.distributeCandies(1000000, 1000000));
    }
}

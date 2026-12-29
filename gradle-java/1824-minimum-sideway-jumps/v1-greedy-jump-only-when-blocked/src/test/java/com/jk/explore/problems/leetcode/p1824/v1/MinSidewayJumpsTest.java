package com.jk.explore.problems.leetcode.p1824.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinSidewayJumpsTest {

    private final MinSidewayJumps solution = new MinSidewayJumps();

    @Test
    void examples() {
        assertEquals(2, solution.minSideJumps(new int[]{0, 1, 2, 3, 0}));
        assertEquals(0, solution.minSideJumps(new int[]{0, 1, 1, 3, 3, 0}));
        assertEquals(2, solution.minSideJumps(new int[]{0, 2, 1, 0, 3, 0}));
        assertEquals(0, solution.minSideJumps(new int[]{0, 0}));
    }
}

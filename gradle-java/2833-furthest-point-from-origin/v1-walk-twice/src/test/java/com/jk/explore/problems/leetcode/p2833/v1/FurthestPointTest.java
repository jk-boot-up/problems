package com.jk.explore.problems.leetcode.p2833.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FurthestPointTest {

    private final FurthestPoint solution = new FurthestPoint();

    @Test
    void examples() {
        assertEquals(3, solution.furthestDistanceFromOrigin("L_RL__R"));
        assertEquals(5, solution.furthestDistanceFromOrigin("_R__LL_"));
        assertEquals(7, solution.furthestDistanceFromOrigin("_______"));
    }
}

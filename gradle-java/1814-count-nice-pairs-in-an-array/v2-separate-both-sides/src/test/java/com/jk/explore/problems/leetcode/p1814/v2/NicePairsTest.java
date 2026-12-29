package com.jk.explore.problems.leetcode.p1814.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class NicePairsTest {

    private final NicePairs solution = new NicePairs();

    @Test
    void examples() {
        assertEquals(2, solution.countNicePairs(new int[]{42, 11, 1, 97}));
        assertEquals(4, solution.countNicePairs(new int[]{13, 10, 35, 24, 76}));
        assertEquals(0, solution.countNicePairs(new int[]{12}));
    }
}

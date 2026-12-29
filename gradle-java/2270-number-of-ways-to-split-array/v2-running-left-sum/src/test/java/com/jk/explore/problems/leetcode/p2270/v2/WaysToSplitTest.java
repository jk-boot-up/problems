package com.jk.explore.problems.leetcode.p2270.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WaysToSplitTest {

    private final WaysToSplit solution = new WaysToSplit();

    @Test
    void examples() {
        assertEquals(2, solution.waysToSplitArray(new int[]{10, 4, -8, 7}));
        assertEquals(2, solution.waysToSplitArray(new int[]{2, 3, 1, 0}));
        assertEquals(0, solution.waysToSplitArray(new int[]{1, 2}));
    }
}

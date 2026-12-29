package com.jk.explore.problems.leetcode.p0532.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class KDiffPairsTest {

    private final KDiffPairs solution = new KDiffPairs();

    @Test
    void examples() {
        assertEquals(2, solution.findPairs(new int[]{3, 1, 4, 1, 5}, 2));
        assertEquals(4, solution.findPairs(new int[]{1, 2, 3, 4, 5}, 1));
        assertEquals(1, solution.findPairs(new int[]{1, 3, 1, 5, 4}, 0));
        assertEquals(2, solution.findPairs(new int[]{-1, -3, 1, 1}, 2));
    }
}

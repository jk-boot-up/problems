package com.jk.explore.problems.leetcode.p3203.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MergeTreesDiameterTest {

    private final MergeTreesDiameter solution = new MergeTreesDiameter();

    @Test
    void examples() {
        assertEquals(3, solution.minimumDiameterAfterMerge(new int[][]{{0, 1}, {0, 2}, {0, 3}}, new int[][]{{0, 1}}));
        assertEquals(5, solution.minimumDiameterAfterMerge(new int[][]{{0, 1}, {0, 2}, {0, 3}, {2, 4}, {2, 5}, {3, 6}, {2, 7}}, new int[][]{{0, 1}, {0, 2}, {0, 3}, {2, 4}, {2, 5}, {3, 6}, {2, 7}}));
        assertEquals(1, solution.minimumDiameterAfterMerge(new int[][]{}, new int[][]{}));
        assertEquals(5, solution.minimumDiameterAfterMerge(new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}}, new int[][]{}));
    }
}

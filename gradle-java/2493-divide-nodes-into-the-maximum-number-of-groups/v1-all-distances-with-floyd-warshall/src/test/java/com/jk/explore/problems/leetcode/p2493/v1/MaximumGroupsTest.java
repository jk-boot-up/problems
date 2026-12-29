package com.jk.explore.problems.leetcode.p2493.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumGroupsTest {

    private final MaximumGroups solution = new MaximumGroups();

    @Test
    void examples() {
        assertEquals(4, solution.magnificentSets(6, new int[][]{{1, 2}, {1, 4}, {1, 5}, {2, 6}, {2, 3}, {4, 6}}));
        assertEquals(-1, solution.magnificentSets(3, new int[][]{{1, 2}, {2, 3}, {3, 1}}));
        assertEquals(5, solution.magnificentSets(5, new int[][]{{1, 2}, {3, 4}}));
        assertEquals(3, solution.magnificentSets(4, new int[][]{{1, 2}, {2, 3}, {3, 4}, {4, 1}}));
    }
}

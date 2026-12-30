package com.jk.explore.problems.leetcode.p3161.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class BlockPlacementQueriesTest {

    private final BlockPlacementQueries solution = new BlockPlacementQueries();

    @Test
    void examples() {
        assertEquals(List.of(false, true, true), solution.getResults(new int[][]{{1, 2}, {2, 3, 3}, {2, 3, 1}, {2, 2, 2}}));
        assertEquals(List.of(true, true, false), solution.getResults(new int[][]{{1, 7}, {2, 7, 6}, {1, 2}, {2, 7, 5}, {2, 7, 6}}));
        assertEquals(List.of(true, false), solution.getResults(new int[][]{{2, 4, 4}, {2, 4, 5}}));
    }
}

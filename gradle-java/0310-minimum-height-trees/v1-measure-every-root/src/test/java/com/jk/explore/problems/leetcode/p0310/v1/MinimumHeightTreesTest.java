package com.jk.explore.problems.leetcode.p0310.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class MinimumHeightTreesTest {

    private final MinimumHeightTrees solution = new MinimumHeightTrees();

    private List<Integer> solve(int n, int[][] edges) {
        List<Integer> out = new ArrayList<>(solution.findMinHeightTrees(n, edges));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of(1), solve(4, new int[][]{{1, 0}, {1, 2}, {1, 3}}));
        assertEquals(List.of(3, 4), solve(6, new int[][]{{3, 0}, {3, 1}, {3, 2}, {3, 4}, {5, 4}}));
        assertEquals(List.of(0), solve(1, new int[][]{}));
        assertEquals(List.of(0, 1), solve(2, new int[][]{{0, 1}}));
    }
}

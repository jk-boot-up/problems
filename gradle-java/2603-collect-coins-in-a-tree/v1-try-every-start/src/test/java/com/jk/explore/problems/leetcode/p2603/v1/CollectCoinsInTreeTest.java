package com.jk.explore.problems.leetcode.p2603.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CollectCoinsInTreeTest {

    private final CollectCoinsInTree solution = new CollectCoinsInTree();

    @Test
    void examples() {
        assertEquals(2, solution.collectTheCoins(new int[]{1, 0, 0, 0, 0, 1}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}}));
        assertEquals(2, solution.collectTheCoins(new int[]{0, 0, 0, 1, 1, 0, 0, 1}, new int[][]{{0, 1}, {0, 2}, {1, 3}, {1, 4}, {2, 5}, {5, 6}, {5, 7}}));
        assertEquals(0, solution.collectTheCoins(new int[]{0}, new int[][]{}));
        assertEquals(0, solution.collectTheCoins(new int[]{1, 1, 1}, new int[][]{{0, 1}, {1, 2}}));
        assertEquals(0, solution.collectTheCoins(new int[]{0, 0, 0}, new int[][]{{0, 1}, {1, 2}}));
        assertEquals(4, solution.collectTheCoins(new int[]{1, 0, 0, 0, 0, 0, 1}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 6}}));
    }
}

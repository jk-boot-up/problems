package com.jk.explore.problems.leetcode.p0947.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MostStonesRemovedTest {

    private final MostStonesRemoved solution = new MostStonesRemoved();

    @Test
    void examples() {
        assertEquals(5, solution.removeStones(new int[][]{{0, 0}, {0, 1}, {1, 0}, {1, 2}, {2, 1}, {2, 2}}));
        assertEquals(3, solution.removeStones(new int[][]{{0, 0}, {0, 2}, {1, 1}, {2, 0}, {2, 2}}));
        assertEquals(0, solution.removeStones(new int[][]{{0, 0}}));
        assertEquals(1, solution.removeStones(new int[][]{{5000, 1}, {5000, 9999}}));
    }
}

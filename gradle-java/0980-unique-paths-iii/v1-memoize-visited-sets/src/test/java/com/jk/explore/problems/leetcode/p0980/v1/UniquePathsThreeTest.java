package com.jk.explore.problems.leetcode.p0980.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class UniquePathsThreeTest {

    private final UniquePathsThree solution = new UniquePathsThree();

    @Test
    void examples() {
        assertEquals(2, solution.uniquePathsIII(new int[][]{{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 2, -1}}));
        assertEquals(4, solution.uniquePathsIII(new int[][]{{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 2}}));
        assertEquals(0, solution.uniquePathsIII(new int[][]{{0, 1}, {2, 0}}));
    }
}

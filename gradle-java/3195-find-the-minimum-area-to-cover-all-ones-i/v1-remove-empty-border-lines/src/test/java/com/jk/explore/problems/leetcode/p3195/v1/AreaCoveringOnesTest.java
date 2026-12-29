package com.jk.explore.problems.leetcode.p3195.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AreaCoveringOnesTest {

    private final AreaCoveringOnes solution = new AreaCoveringOnes();

    @Test
    void examples() {
        assertEquals(6, solution.minimumArea(new int[][]{{0, 1, 0}, {1, 0, 1}}));
        assertEquals(1, solution.minimumArea(new int[][]{{1, 0}, {0, 0}}));
        assertEquals(4, solution.minimumArea(new int[][]{{0, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 0}}));
    }
}

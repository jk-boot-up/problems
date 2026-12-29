package com.jk.explore.problems.leetcode.p0403.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FrogJumpTest {

    private final FrogJump solution = new FrogJump();

    @Test
    void examples() {
        assertTrue(solution.canCross(new int[]{0, 1, 3, 5, 6, 8, 12, 17}));
        assertFalse(solution.canCross(new int[]{0, 1, 2, 3, 4, 8, 9, 11}));
        assertFalse(solution.canCross(new int[]{0, 2}));
        assertTrue(solution.canCross(new int[]{0, 1}));
        assertFalse(solution.canCross(new int[]{0, 1, 3, 6, 10, 13, 15, 18, 2000000000}));
    }
}
